import logging
import json
from typing import Dict, List
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

logger = logging.getLogger(__name__)
router = APIRouter()

class WebSocketConnectionManager:
    """Tracks active socket sessions grouped by dynamic multi-agent workflow subscription ID."""
    def __init__(self):
        # Maps workflow_id -> list of active WebSockets
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, workflow_id: str):
        await websocket.accept()
        if workflow_id not in self.active_connections:
            self.active_connections[workflow_id] = []
        self.active_connections[workflow_id].append(websocket)
        logger.info(f"WebSocket client subscribed to workflow stream: {workflow_id}")

    def disconnect(self, websocket: WebSocket, workflow_id: str):
        if workflow_id in self.active_connections:
            self.active_connections[workflow_id].remove(websocket)
            if not self.active_connections[workflow_id]:
                del self.active_connections[workflow_id]
        logger.info(f"WebSocket client disconnected from workflow stream: {workflow_id}")

    async def broadcast_to_workflow(self, workflow_id: str, message: dict):
        """Send a real-time event block to all active socket client subscribers on a thread."""
        if workflow_id not in self.active_connections:
            return
            
        payload = json.dumps(message)
        dead_connections = []
        
        for connection in self.active_connections[workflow_id]:
            try:
                await connection.send_text(payload)
            except Exception as e:
                logger.error(f"Failed to transmit socket frame: {e}")
                dead_connections.append(connection)
                
        # Clean up failed sockets
        for dead in dead_connections:
            self.disconnect(dead, workflow_id)

ws_manager = WebSocketConnectionManager()

@router.websocket("/ws/workflows/{workflow_id}")
async def websocket_workflow_stream(websocket: WebSocket, workflow_id: str):
    """Establishes real-time persistent tunnel to stream execution states and model thought tokens."""
    await ws_manager.connect(websocket, workflow_id)
    try:
        while True:
            # Keep socket alive and receive client inputs (if any)
            data = await websocket.receive_text()
            logger.debug(f"Received from WebSocket client: {data}")
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket, workflow_id)
    except Exception as e:
        logger.error(f"WebSocket execution error: {e}")
        ws_manager.disconnect(websocket, workflow_id)
