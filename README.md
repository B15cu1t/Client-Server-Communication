# TCP Chat Server

A multi-client TCP chat application built in Python with a class-based server architecture.

## What it does

- Multiple clients can connect simultaneously and chat in real time
- Server is implemented as a class with multi-threaded connection handling
- Messages are broadcast to all connected clients instantly
- Each client connects with a username

## How it works

- `Server.py` — class-based server, accepts connections on port 3000, spawns a thread per client, broadcasts messages to everyone
- `Client.py` — connects to the server, sends username on join, receives and sends messages concurrently via threading

## How to run

**Start the server:**
```
python Server.py
```

**Connect a client (in a new terminal):**
```
python Client.py
```

Type `exit` to disconnect.

## Built with

Python · Sockets · OOP · Threading

## Author

Teo Gjurevski — [github.com/B15cu1t](https://github.com/B15cu1t)
