import importlib
import inspect
import re
from functools import lru_cache
from pathlib import Path

import yaml

from seaqa_ai.skills.parser import split_skill_document
from seaqa_ai.utils.tools import BasicTool
from seaqa_ai.utils.tools.search_tools import DocumentsSearch, IssuesSearch, TasksSearch
from seaqa_ai.utils.tools.get_records import GetRecords



TOOLS_PACKAGE = 'seaqa_ai.agent.tools'
TOOLS_DIR = Path(__file__).resolve().parent.parent / 'tools'
SKILLS_DIR = Path(__file__).resolve().parent.parent / 'skills'


def _tool_importer(tool_name):
    module = importlib.import_module(f'{TOOLS_PACKAGE}.{tool_name}')
    tool_classes = [
        tool_class
        for _, tool_class in inspect.getmembers(module, inspect.isclass)
        if (
            tool_class is not BasicTool
            and tool_class.__module__ == module.__name__
            and issubclass(tool_class, BasicTool)
        )
    ]
    if len(tool_classes) != 1:
        raise ValueError(
            f'Tool module {tool_name!r} must define exactly one BasicTool subclass'
        )
    return tool_classes[0]


@lru_cache
def get_tools_map():
    tools = {
        tool_file.stem: _tool_importer(tool_file.stem)
        for tool_file in TOOLS_DIR.iterdir()
        if (
            tool_file.is_file()
            and tool_file.suffix == '.py'
            and not tool_file.name.startswith('_')
        )
    }
    tools.update({
        'documents_search': DocumentsSearch,
        'issues_search': IssuesSearch,
        'tasks_search': TasksSearch,
        'get_records': GetRecords,
    })
    return tools

@lru_cache
def get_skill_map() -> dict[str, dict[str, str]]:
    skills_map = {}

    for event_dir in SKILLS_DIR.iterdir():
        if event_dir.name.startswith('.') or not event_dir.is_dir():
            continue

        phases = {}
        for skill_file in event_dir.iterdir():
            if (
                skill_file.name.startswith('.')
                or not skill_file.is_file()
                or skill_file.suffix != '.md'
            ):
                continue
            skill = skill_file.read_text(encoding='utf-8')
            _validate_skill(skill, event_dir.name, skill_file.stem)
            phases[skill_file.stem] = skill

        if phases:
            skills_map[event_dir.name] = phases

    return skills_map


def _validate_skill(skill, event, phase):
    try:
        metadata_text, _ = split_skill_document(skill)
    except ValueError as error:
        raise ValueError(f'Skill {event}/{phase} must contain the required metadata separator') from error
    try:
        metadata = yaml.safe_load(metadata_text)
    except yaml.YAMLError as error:
        raise ValueError(f'Skill {event}/{phase} metadata must be valid YAML') from error
    if not isinstance(metadata, dict):
        raise ValueError(f'Skill {event}/{phase} metadata must be an object')
    if metadata.get('event') != event or metadata.get('phase') != phase:
        raise ValueError(f'Skill metadata must match its path: {event}/{phase}')
    if not isinstance(metadata.get('description'), str) or not metadata['description'].strip():
        raise ValueError(f'Skill {event}/{phase} requires a description')
    tool_names = metadata.get('tools')
    if not isinstance(tool_names, list) or not all(isinstance(name, str) for name in tool_names):
        raise ValueError(f'Skill {event}/{phase} tools must be a string array')
    if phase not in ('prelude', 'analysis') and 'get_records' in tool_names:
        raise ValueError(f'Only prelude and analysis skills may use get_records: {event}/{phase}')
    if phase != 'regeneration' and {'modify_suggestion', 'remove_suggestion'} & set(tool_names):
        raise ValueError(f'Only regeneration skills may edit or remove suggestions: {event}/{phase}')
