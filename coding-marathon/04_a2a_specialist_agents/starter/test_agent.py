# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Send a test message to a local A2A agent and check its response."""
import argparse, asyncio, httpx
from a2a.client import create_client, ClientConfig
from a2a.helpers import new_text_message
from a2a.types import Role, SendMessageRequest, TaskState

async def smoke(port):
    url = f'http://127.0.0.1:{port}'
    async with httpx.AsyncClient(timeout=httpx.Timeout(120,connect=10)) as http:
        response = await http.get(url+'/.well-known/agent-card.json')
        response.raise_for_status()
        card = response.json()
        assert any(i['protocolVersion']=='1.0' and i['protocolBinding']=='JSONRPC' for i in card['supportedInterfaces'])
        client = await create_client(agent=url,client_config=ClientConfig(streaming=False,httpx_client=http))
        try:
            request = SendMessageRequest(message=new_text_message(text='Hello',role=Role.ROLE_USER))
            final = None
            async for chunk in client.send_message(request):
                if chunk.HasField('task'):
                    final = chunk.task
            assert final is not None and final.status.state == TaskState.TASK_STATE_COMPLETED
            assert final.artifacts
            print(final)
        finally:
            await client.close()

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--port',type=int,default=12001)
    asyncio.run(asyncio.wait_for(smoke(parser.parse_args().port),180))
