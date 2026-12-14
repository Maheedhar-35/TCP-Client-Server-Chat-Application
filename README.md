# TCP Client-Server Chat Application

A simple command-line chat application built in Python using TCP
sockets. The client connects to a server, sends text messages, receives
replies, and can end the conversation by typing `exit`.

## Project Structure

``` text
.
├── Client_chatbot.py
├── Server_chatbot.py
└── README.md
```

## Requirements

-   Python 3.x
-   Two terminals (or two computers on the same network)
-   Both devices must be able to communicate over the network

No external Python packages are required. The project uses Python's
built-in `socket` module.

## How It Works

### Server (`Server_chatbot.py`)

1.  Creates a TCP socket.
2.  Binds to `0.0.0.0` on port `7070`, allowing connections through the
    machine's network interfaces.
3.  Starts listening for incoming connections.
4.  Accepts a client connection and displays the client's address.
5.  Receives a message from the client and displays it.
6.  Reads a reply from the server operator and sends it back to the
    client.
7.  Ends the current client session when either side sends `exit`.
8.  Asks whether the operator wants to stop the server. If not, it waits
    for another client.

### Client (`Client_chatbot.py`)

1.  Creates a TCP socket.
2.  Connects to the server using the configured server IP address and
    port.
3.  Reads a message from the user and sends it to the server.
4.  Waits for the server's reply and displays it.
5.  Ends the connection when either side sends `exit`.

## Important: Configure the Connection

The current files have different port numbers:

-   The server listens on port **7070**.
-   The client attempts to connect to port **8989**.

These values must match for the connection to work. Update the client's
connection line to use the server's port:

``` python
c.connect(('10.167.162.248', 7070))
```

Replace `10.167.162.248` with the server computer's actual IP address.

If both scripts are running on the same computer, you can use:

``` python
c.connect(('127.0.0.1', 7070))
```

Keep the server's bind address as `0.0.0.0` if clients on other devices
need to connect.

## How to Run

1.  Open `Server_chatbot.py` and `Client_chatbot.py`.

2.  Make sure the client IP address and port match the server's address
    and port.

3.  Open a terminal in the project folder.

4.  Start the server:

    ``` bash
    python Server_chatbot.py
    ```

5.  Open a second terminal and start the client:

    ``` bash
    python Client_chatbot.py
    ```

6.  Type a message in the client terminal. The server operator can type
    a reply when prompted.

7.  Type `exit` to end the chat session.

Run the server before starting the client.

## Example Conversation

``` text
Client:
You: Hello!

Server:
Client 1: Hello!
You: Hi! How can I help?

Client:
Server: Hi! How can I help?
You: exit
```

## Current Limitations

-   The server handles clients one at a time; it does not use threads.
-   Messages are sent as plain text without encryption.
-   The application uses a basic `recv(1024)` call, so it is intended
    for short messages.
-   There is no message framing or authentication.
-   The client currently uses a fixed server IP address and port.

## Possible Improvements

-   Add multithreading to support multiple clients simultaneously.
-   Add message framing so longer messages are handled reliably.
-   Add usernames and chat history.
-   Add authentication and encrypted communication.
-   Move the server IP address and port into configurable settings.

## License

Add a license here if you intend to publish or distribute this project.
