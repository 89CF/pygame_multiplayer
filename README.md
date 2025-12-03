# Multiplayer Pygame Game

A simple multiplayer game where players can move around and see each other in real-time.

## Requirements

```bash
pip install pygame
```

## How to Run

1. **Start the Server** (in one terminal):
```bash
python server.py
```

2. **Start Client(s)** (in separate terminals):
```bash
python client.py
```

You can run multiple clients to see multiple players!

## Controls

- **WASD** or **Arrow Keys**: Move your player
- Each player has a different color
- You'll see "You (P#)" above your player

## How It Works

- Server manages all player positions
- Clients send their position updates to the server
- Server broadcasts all player positions to all clients
- Each client renders all players on screen
