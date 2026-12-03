# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
import argparse
import uvicorn
from starlette.applications import Starlette
from a2a.types import AgentCard, AgentCapabilities, AgentInterface, AgentSkill
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from agent_executor import ExampleExecutor

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=12001)
    args = parser.parse_args()
    skill = AgentSkill(id='example', name='Example', description='Static response only', tags=['example'], examples=['Hello'], input_modes=['text/plain'], output_modes=['text/plain'])
    card = AgentCard(name='example_agent', description='Static example', version='1.0.0', supported_interfaces=[AgentInterface(protocol_binding='JSONRPC',protocol_version='1.0',url=f'http://{args.host}:{args.port}/')], capabilities=AgentCapabilities(streaming=False),default_input_modes=['text/plain'],default_output_modes=['text/plain'],skills=[skill])
    handler = DefaultRequestHandler(agent_executor=ExampleExecutor(), task_store=InMemoryTaskStore(), agent_card=card)
    app = Starlette(routes=create_agent_card_routes(card)+create_jsonrpc_routes(handler,'/'))
    uvicorn.run(app,host=args.host,port=args.port)

if __name__ == '__main__':
    main()
