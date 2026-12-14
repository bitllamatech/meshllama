# MeshLlama

**AI-powered communication over decentralized LoRa mesh networks.**

MeshLlama is a Python implementation of AI responses over Meshtastic, enabling users to interact with large language models through radio communication without requiring direct internet access, Wi-Fi, or cellular connectivity.

The project bridges decentralized radio networks with artificial intelligence, making AI accessible even in remote locations or during communication infrastructure outages.

## Features

- AI-generated responses over Meshtastic.
- Long-range communication using LoRa.
- No internet connection required on the user's device.
- Support for local and remote AI models.
- Compact responses optimized for LoRa bandwidth.
- Automatic message processing.
- Optional internet search using the `/search` command.
- Support for Bulgarian and Latin transliteration.
- USB serial communication with Meshtastic devices.
- Compatible with existing Meshtastic networks.

## How it works

```text
User
  |
Meshtastic Device
  |
LoRa Mesh Network
  |
Meshtastic Gateway
  |
MeshLlama (Python)
  |
AI Model / Ollama / AI API
  |
Generated Response
  |
LoRa Mesh Network
  |
User
```

MeshLlama listens for incoming Meshtastic messages, processes them through an AI model and transmits the generated responses back to the sender over the mesh network.

When connected to a locally hosted AI model, the entire system can operate without internet access.

## Installation

### Requirements

- Python 3.10+
- Meshtastic-compatible LoRa device
- USB serial connection
- Local or remote AI backend

### Install dependencies

```bash
python -m pip install --upgrade meshtastic pypubsub requests pyserial
```

### Run MeshLlama

```bash
python meshllama.py
```

## Usage

Send a message to the MeshLlama node using any compatible Meshtastic client.

Example:

```text
User: How can I purify water?

MeshLlama: Bring water to a rolling boil for at least one minute to kill most disease-causing microorganisms.
```

For internet-assisted responses, when the gateway has internet access:

```text
/search What is the weather in Sofia?
```

## Use cases

- Off-grid artificial intelligence
- Emergency communication
- Disaster response
- Remote communities
- Survival assistance
- Decentralized information access
- Internet-independent AI infrastructure
- Community-operated AI gateways

## Limitations

LoRa is a low-bandwidth communication technology. Response length, transmission frequency and delivery reliability depend on network conditions, radio configuration and regional duty-cycle restrictions.

Offline operation requires a locally available AI model and a powered gateway.

## Vision

Artificial intelligence should not depend entirely on centralized communication infrastructure.

MeshLlama aims to make AI accessible through decentralized, community-owned radio networks, even when traditional internet and cellular networks are unavailable.

**No cellular network. No Wi-Fi. Just radio and AI.**

## Related projects

- [Meshtastic](https://meshtastic.org/)
- [Ollama](https://ollama.com/)
- [Vrlin AI](https://vrlin.co/ai/)

---

**MeshLlama — Intelligence beyond the internet.**