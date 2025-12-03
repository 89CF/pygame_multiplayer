import socket
import pickle
import threading

class GameServer:
    def __init__(self, host='localhost', port=5555):
        self.host = host
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.players = {}
        self.player_id = 0
        self.lock = threading.Lock()
        
    def start(self):
        self.server.bind((self.host, self.port))
        self.server.listen()
        print(f"Server started on {self.host}:{self.port}")
        print("Waiting for connections...")
        
        while True:
            conn, addr = self.server.accept()
            print(f"Connected to: {addr}")
            
            with self.lock:
                current_id = self.player_id
                self.players[current_id] = {'x': 400, 'y': 300, 'color': self.get_color(current_id)}
                self.player_id += 1
            
            thread = threading.Thread(target=self.handle_client, args=(conn, current_id))
            thread.start()
    
    def get_color(self, player_id):
        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]
        return colors[player_id % len(colors)]
    
    def handle_client(self, conn, player_id):
        try:
            # Send player their ID
            conn.send(pickle.dumps(player_id))
            
            while True:
                data = conn.recv(4096)
                if not data:
                    break
                
                # Receive player position update
                player_data = pickle.loads(data)
                
                with self.lock:
                    if player_id in self.players:
                        self.players[player_id].update(player_data)
                    
                    # Send all players data back
                    conn.sendall(pickle.dumps(self.players))
        
        except Exception as e:
            print(f"Error with player {player_id}: {e}")
        
        finally:
            with self.lock:
                if player_id in self.players:
                    del self.players[player_id]
                    print(f"Player {player_id} disconnected")
            conn.close()

if __name__ == "__main__":
    server = GameServer()
    server.start()
