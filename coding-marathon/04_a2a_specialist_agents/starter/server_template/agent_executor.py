# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
import logging
from agent import ExampleAgent
from a2a.helpers import get_message_text, new_task_from_user_message, new_text_part
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import TaskState

class ExampleExecutor(AgentExecutor):
    def __init__(self):
        self.agent = ExampleAgent()

    async def execute(self, context: RequestContext, event_queue: EventQueue):
        message = context.message
        if message is None:
            raise ValueError('Missing message')
        task = context.current_task or new_task_from_user_message(message)
        await event_queue.enqueue_event(task)
        updater = TaskUpdater(event_queue=event_queue, task_id=task.id, context_id=task.context_id)
        await updater.update_status(state=TaskState.TASK_STATE_WORKING)
        try:
            query = get_message_text(message)
            if not query.strip():
                raise ValueError('Empty request')
            result = await self.agent.invoke(query, task.context_id)
            await updater.add_artifact(parts=[new_text_part(text=result, media_type='text/plain')], name='response')
            await updater.complete()
        except Exception:
            logging.getLogger(__name__).exception('Execution failed')
            await updater.update_status(state=TaskState.TASK_STATE_FAILED)

    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        raise NotImplementedError('Cancellation is not implemented in this example')
