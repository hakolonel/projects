import pyautogui
import io
import socket
import struct
import time

host = '127.0.0.1'
port = 8081


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((host, port))


while True:
    screenshot = pyautogui.screenshot()

    # Encode the frame
    frame_buffer = io.BytesIO()
    screenshot.save(frame_buffer, format='JPEG')
    frame_data = frame_buffer.getvalue()

    frame_size = len(frame_data) 
    client_socket.sendall(struct.pack('>L',frame_size))


    # Send the frame
    client_socket.sendall(frame_data)

    time.sleep(0.1)