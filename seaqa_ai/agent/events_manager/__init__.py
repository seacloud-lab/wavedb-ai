from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import uuid4

from seaqa_ai import config
from seaqa_ai.agent.models import AgentTask
from seaqa_ai.agent.tasks_manager.constants import AGENT_TASK_SCHEMA_VERSION

from .constants import EVENT_TYPE_GITHUB_ISSUE_COMMENT_ADDED

logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from seaqa_ai.agent.models import AgentEvent


class EventsManager:
    """Coordinate event sources and submit accepted events to the task queue."""

    def __init__(self, app):
        from .events_collector.redis_collector import RedisEventsCollector

        self._task_manager = app.task_manager
        self._redis_collector = RedisEventsCollector(app.redis_client.connection)

    def start(self) -> None:
        self._redis_collector.start(self.handle)
        logger.info('Events manager started')

    def stop(self) -> None:
        self._redis_collector.stop()
        logger.info('Events manager stopped')

    def handle(self, event: AgentEvent) -> bool:
        if not self._should_process(event):
            logger.debug(
                'Ignoring no-op agent event (source=%s type=%s record=%s)',
                event.source_type,
                event.event_type,
                event.record_id,
            )
            return True
        return self._task_manager.submit(
            AgentTask(
                schema_version=AGENT_TASK_SCHEMA_VERSION,
                task_id=str(uuid4()),
                project_uuid=event.project_uuid,
                trigger_event=event,
                created_at=datetime.now(timezone.utc),
            )
        )

    @staticmethod
    def _should_process(event: AgentEvent) -> bool:
        if event.source_type == 'github_issue' and event.event_type == EVENT_TYPE_GITHUB_ISSUE_COMMENT_ADDED:
            new_values = event.event.get('new_value') or {}
            author = str(new_values.get('author') or '').strip().lower()
            return not author.endswith('[bot]')
        return True
