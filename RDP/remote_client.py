import socket
import threading
import time
from pynput.keyboard import Controller as KeyboardController, Key
from pynput.mouse import Controller as MouseController, Button

def create_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("10.0.0.6", 8080))
    print("Connected to server")
    return client






def handle_keyboard(keyboard, data):
    SPECIAL = {"\b": Key.backspace, "\n": Key.enter, "\t": Key.tab}
    for char in data:
        if char in SPECIAL:
            keyboard.press(SPECIAL[char])
            keyboard.release(SPECIAL[char])
        elif char.isprintable():
            keyboard.press(char)
            keyboard.release(char)
            

def handle_mouse(mouse, data):
    try:
        parts = data.strip().replace(",", " ").split()       
        msg_type = parts[0]
        if msg_type == "move":
            x = int(parts[1])
            y = int(parts[2])
            mouse.position = (x, y)

        elif msg_type == "click":
            coords = data.split(',')
            x = int(coords[1])
            y = int(coords[2])
            mouse.position = (x, y)
            mouse.click(Button.left)

        elif msg_type == "scroll":
            print(f"Scroll: {data}")
    except:
        pass  # silently ignore bad parses


def listen_for_commands(client_socket):
    keyboard = KeyboardController()
    mouse = MouseController()
    buffer = ""

    while True:
        raw = client_socket.recv(4096).decode('utf-8', errors='ignore')
        if not raw:
            print("Server disconnected")
            break

        buffer += raw

        while True:
            if buffer.startswith("move "):
                end = next_start(buffer)
                if end == -1:
                    end = len(buffer)
                msg = buffer[:end].strip()
                if msg:
                    print(f"Received: {msg}")
                    handle_mouse(mouse, msg)
                buffer = buffer[end:].lstrip()

            elif buffer.startswith("click,"):
                end = next_start(buffer)
                if end == -1:
                    end = len(buffer)
                msg = buffer[:end].strip()
                if msg:
                    print(f"Received: {msg}")
                    handle_mouse(mouse, msg)
                buffer = buffer[end:].lstrip()

            elif buffer.startswith("scroll,"):
                end = next_start(buffer)
                if end == -1:
                    end = len(buffer)
                msg = buffer[:end].strip()
                if msg:
                    print(f"Received: {msg}")
                    handle_mouse(mouse, msg)
                buffer = buffer[end:].lstrip()

            else:
                i = 0
                while i < len(buffer) and not buffer[i:].startswith(("move ", "click,", "scroll,")):
                    i += 1
                if i > 0:
                    msg = buffer[:i]
                    print(f"Received keys: {msg}")
                    handle_keyboard(keyboard, msg)
                    buffer = buffer[i:]
                else:
                    break  

        if len(buffer) > 10240:
            buffer = buffer[-1024:]

def next_start(buffer):
    found = [buffer.find(p, 1) for p in ("move ", "click,", "scroll,")]
    found = [f for f in found if f != -1]
    return min(found) if found else len(buffer)

if __name__ == "__main__":
    client_socket = create_client()
    
    listener_thread = threading.Thread(target=listen_for_commands, args=(client_socket,), daemon=True)
    listener_thread.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Client shutting down...")
        client_socket.close()