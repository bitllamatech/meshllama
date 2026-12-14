
<div align="center">

<img src="./logo.png" alt="MeshLlama Logo" width="90">

# MeshLlama

### Intelligence beyond the internet.

**AI-powered communication over decentralized LoRa mesh networks.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Meshtastic](https://img.shields.io/badge/Meshtastic-Compatible-67EA94?style=for-the-badge)
![LoRa](https://img.shields.io/badge/LoRa-Mesh-0099CC?style=for-the-badge)
![AI](https://img.shields.io/badge/AI-Powered-8B5CF6?style=for-the-badge)
![Offline](https://img.shields.io/badge/Offline-Capable-orange?style=for-the-badge)

**No cellular network. No Wi-Fi. Just radio and AI.**

[Features](#-features) •
[Architecture](#-architecture) •
[Installation](#-installation) •
[Usage](#-usage) •
[Roadmap](#-roadmap)

</div>

---

## 🌍 Overview

**MeshLlama** is an open-source Python gateway that brings artificial intelligence to decentralized LoRa mesh networks through the Meshtastic protocol.

It enables users to interact with large language models, retrieve information and perform internet-assisted searches using radio communication — without requiring direct access to the internet, Wi-Fi or cellular networks.

By connecting radio networks with local and remote AI models, MeshLlama creates an alternative information layer that can operate independently of traditional communication infrastructure.

> Artificial intelligence should be accessible wherever radio waves can reach.

## ⚡ Features

| Feature | Description |
| :--- | :--- |
| 🧠 AI inference | Access large language models through Meshtastic |
| 📡 Radio communication | Long-range communication using LoRa |
| 🔌 Offline capability | Internet-independent operation with a local AI backend |
| 🌐 Web search | Retrieve internet information using `/search` |
| 🔍 Source extraction | Compact source domains instead of long URLs |
| 📦 Packet splitting | Automatically split long responses into smaller packets |
| 🔢 Packet numbering | Number message fragments for easier reconstruction |
| 🇧🇬 Bulgarian support | Bulgarian language processing and local transliteration |
| 📥 Request queue | Process multiple incoming requests |
| 🛡️ Duplicate protection | Prevent repeated processing of incoming packets |
| 🔄 Auto-reconnection | Restore interrupted serial connections |
| ✉️ Direct messages | Return AI responses directly to the requesting node |
| 📶 ACK requests | Request Meshtastic delivery acknowledgements |
| 🖥️ USB connectivity | Communicate with Meshtastic devices through serial ports |

## 🏗️ Architecture

```mermaid
flowchart TD
    A["👤 User"] <-->|Messages| B["📱 Meshtastic Device"]
    B <-->|LoRa Radio| C["📡 Decentralized Mesh Network"]
    C <-->|LoRa Radio| D["📡 Gateway Device"]
    D <-->|USB Serial| E["🦙 MeshLlama"]
    E <-->|Inference| F["🧠 Local AI / Ollama"]
    E <-->|API| G["☁️ Remote AI"]
    E <-->|Optional| H["🌐 Internet Search"]

    style E fill:#2563eb,color:#fff,stroke:#1d4ed8
    style F fill:#15803d,color:#fff
    style G fill:#7c3aed,color:#fff
    style H fill:#c2410c,color:#fff
```

MeshLlama listens for incoming Meshtastic messages, processes them through an AI backend, optimizes the generated responses for LoRa bandwidth and transmits them back to the requesting node.

Intermediate Meshtastic nodes can relay messages, extending communication beyond the direct radio range of individual devices.

### Operating modes

| Mode | User internet | Gateway internet |
| :--- | :---: | :---: |
| Local AI | ❌ | ❌ |
| Remote AI | ❌ | ✅ |
| Internet search | ❌ | ✅ |

Local AI operation requires a configured local inference backend.

## 📥 Installation

### Requirements

- Python 3.10 or newer
- Meshtastic-compatible LoRa device
- USB serial connection
- Local or remote AI backend
- Windows, Linux or macOS with compatible dependencies

### 1. Clone the repository

```bash
git clone https://github.com/bitllamatech/meshllama.git
cd meshllama
```

### 2. Install dependencies

```bash
python -m pip install --upgrade meshtastic pypubsub requests pyserial
```

### 3. Connect your device

Connect a Meshtastic-compatible device to your computer using a USB data cable.

Make sure the device is configured for the correct regional frequency and mesh network.

### 4. Configure the AI backend

Configure the AI endpoint and model settings in `meshllama.py`.

For fully offline operation, configure a compatible locally hosted AI backend.

### 5. Start MeshLlama

```bash
python meshllama.py
```

Your gateway is now ready to receive AI requests over the mesh network.

## 💬 Usage

Send a direct message to the MeshLlama node using any compatible Meshtastic client.

### Ask artificial intelligence

```text
USER > What is MeshLlama?

AI > MeshLlama connects artificial intelligence
     to decentralized LoRa radio networks,
     enabling AI access without direct internet.
```

### Search the internet

When the gateway has internet connectivity:

```text
USER > /search What is the weather in Sofia?
```

MeshLlama retrieves relevant internet information, generates a compact response and returns it over the radio network.

### Available commands

| Command | Description |
| :--- | :--- |
| `Your question` | Generate an AI response |
| `/search <query>` | Perform an internet-assisted AI search |
| `/ping` | Check gateway availability |
| `/status` | Request gateway status |
| `/help` | Display available commands |

## 📊 Technical specifications

| Parameter | Specification |
| :--- | :--- |
| Programming language | Python |
| Radio technology | LoRa |
| Mesh protocol | Meshtastic |
| Device interface | USB Serial |
| Maximum message fragment | 180 bytes |
| Request queue capacity | 20 requests |
| Message fragmentation | Automatic |
| Fragment numbering | Supported |
| Duplicate detection | Supported |
| Delivery acknowledgement | Meshtastic ACK requests |
| Internet search | Optional |
| Transliteration | Local processing |
| AI backend | Configurable API |

## 📡 Why LoRa?

Unlike conventional communication technologies, LoRa enables long-range, low-power radio communication without requiring centralized network infrastructure.

Combined with Meshtastic, compatible devices can form decentralized mesh networks and relay messages between participants.

| Capability | Cellular | Wi-Fi | LoRa Mesh |
| :--- | :---: | :---: | :---: |
| Infrastructure-independent communication | ❌ | ⚠️ | ✅ |
| Long-range communication | ✅ | ❌ | ✅ |
| Low-power operation | ⚠️ | ⚠️ | ✅ |
| No mobile subscription required | ❌ | ✅ | ✅ |
| Community-operated mesh | ❌ | ⚠️ | ✅ |
| High-bandwidth communication | ✅ | ✅ | ❌ |

MeshLlama extends these networks beyond messaging by introducing AI-powered information services.

## 🛠️ Use cases

- 🏕️ **Off-grid AI** — Access artificial intelligence in remote locations.
- 🚨 **Emergency communication** — Supplement conventional communication systems during outages.
- 🌪️ **Disaster response** — Provide access to information when infrastructure is disrupted.
- 🏔️ **Remote communities** — Share AI resources across isolated areas.
- 🌱 **Survival assistance** — Access practical knowledge without direct internet connectivity.
- 🔬 **Research** — Experiment with AI over constrained communication protocols.
- 🌍 **Decentralized infrastructure** — Build community-operated information networks.
- 🤖 **IoT applications** — Connect intelligent services to low-bandwidth radio devices.

## ⚠️ Limitations

LoRa is designed for low-bandwidth communication, not high-speed data transfer.

Network performance depends on:

- Radio frequency and modem configuration.
- Distance, terrain and antenna quality.
- Network congestion and available relay nodes.
- Regional duty-cycle regulations.
- Gateway power availability.
- AI backend availability.

Packet delivery is not guaranteed. Meshtastic acknowledgements do not guarantee successful delivery of an entire multi-packet response.

Fully offline operation requires a powered gateway and a locally available AI model.

AI-generated information may contain errors and should not replace professional advice or official emergency services.

## 💳 Bitcoin payments & x402 services (Planned)

MeshLlama aims to extend decentralized radio communication into a programmable economic layer, enabling payments and access to software services without direct internet connectivity on the user's device.

### Bitcoin over LoRa

- Locally signed Bitcoin transactions transmitted over the mesh.
- Transaction broadcasting through internet-connected or satellite-connected gateways.
- Transaction status and confirmation notifications returned over radio.
- Optional Lightning Network integration for micropayments.
- Non-custodial architecture where private keys remain on the user's device.
- Store-and-forward transaction delivery during connectivity outages.

### x402 over LoRa — SaaS beyond the internet

A planned radio-to-HTTP bridge will allow users and autonomous AI agents to access x402-compatible paid APIs through compact mesh messages.

```mermaid
sequenceDiagram
    participant U as User / AI Agent
    participant M as LoRa Mesh
    participant G as MeshLlama Gateway
    participant S as x402 SaaS Provider
    U->>M: Service request
    M->>G: Relay request
    G->>S: HTTP API request
    S-->>G: HTTP 402 payment requirements
    G-->>M: Compact payment challenge
    M-->>U: Payment requirements
    U->>M: Signed payment authorization
    M->>G: Relay authorization
    G->>S: Request with payment authorization
    S-->>G: Payment verification and service result
    G-->>M: Compact response
    M-->>U: Service result
```

Potential services include AI inference, translation, weather information, market data, blockchain queries, distributed computing and other low-bandwidth APIs.

The gateway will translate compact radio requests into standard HTTP requests and relay payment requirements and service responses back to the user. Payment authorizations will use the assets and networks supported by the selected x402 provider. Bitcoin and Lightning integrations are separate planned payment mechanisms, not assumed native x402 capabilities.

### Connectivity and settlement

| Service | User internet | Gateway connectivity |
| :--- | :---: | :--- |
| Local SaaS / AI | ❌ | Not required |
| Remote SaaS / x402 | ❌ | Internet or satellite backhaul |
| Bitcoin transaction submission | ❌ | Blockchain connectivity for broadcast |
| Lightning payments | ❌ | Connectivity to the Lightning network |
| Deferred transaction relay | ❌ | Required eventually for settlement |

A fully disconnected mesh can transport signed transactions and payment intents, but cannot independently guarantee blockchain settlement or access remote SaaS providers. These features are proposed and are not yet implemented.

## 🗺️ Roadmap

### Core infrastructure

- [x] Meshtastic integration
- [x] AI-powered responses
- [x] Remote AI API integration
- [x] Internet-assisted search
- [x] Automatic message fragmentation
- [x] Packet numbering
- [x] Duplicate message protection
- [x] Request queue management
- [x] Automatic serial reconnection
- [x] Bulgarian transliteration
- [ ] Native Ollama backend
- [ ] Automatic backend failover
- [ ] Application-level packet retransmission
- [ ] Automatic response reconstruction
- [ ] Message compression

### Decentralized AI network

- [ ] Automatic AI gateway discovery
- [ ] Multiple AI providers across the mesh
- [ ] Distributed request routing
- [ ] User-selectable AI models
- [ ] Distributed knowledge caching
- [ ] BitLlama integration
- [ ] Optional Bitcoin and Lightning payments
- [ ] Compact signed Bitcoin transaction transport
- [ ] Blockchain broadcast and confirmation gateway
- [ ] Non-custodial payment authorization
- [ ] Offline transaction queue and deferred broadcast
- [ ] x402-compatible radio-to-HTTP bridge
- [ ] Paid SaaS and API access over LoRa
- [ ] Service discovery and pricing over mesh
- [ ] Autonomous AI agent micropayments
- [ ] Replay protection, payment deduplication and secure request authentication
- [ ] Satellite-connected AI gateways
- [ ] MeshCore compatibility

## 🔮 Vision

Today, access to artificial intelligence largely depends on centralized communication infrastructure, internet service providers and mobile networks.

MeshLlama explores an alternative.

Imagine a network of thousands of independently operated radio devices, connected to community-owned AI gateways, sharing knowledge across cities, rural areas and remote regions.

Even when conventional internet access becomes unavailable, people could continue communicating and accessing locally hosted intelligence.

The long-term goal is to create a decentralized AI information layer built on community-operated radio networks.

**Radio becomes the transport.**

**Artificial intelligence becomes the service.**

**The community becomes the infrastructure.**

**Bitcoin becomes an optional settlement layer.**

**x402 becomes a bridge to paid digital services.**

The broader vision is an alternative digital economy where people and autonomous agents can communicate, access software, exchange value and consume paid services over community-operated radio networks, without requiring direct internet access.

## 🤝 Contributing

Contributions, experiments, hardware integrations and new ideas are welcome.

Whether you are interested in artificial intelligence, amateur radio, decentralized computing, embedded systems or resilient communication infrastructure, you can help develop MeshLlama.

- Report bugs through GitHub Issues.
- Suggest new features.
- Improve documentation.
- Submit pull requests.
- Deploy and test your own AI gateway.

## 🔗 Related projects

| Project | Description |
| :--- | :--- |
| [BitLlama](https://bitllama.app/) | Decentralized AI computing infrastructure |
| [Meshtastic](https://meshtastic.org/) | Open-source decentralized LoRa mesh networking |
| [Ollama](https://ollama.com/) | Local large language model inference |
| [Vrlin AI](https://vrlin.co/ai/) | Artificial intelligence platform |
| [MeshCore](https://meshcore.co.uk/) | Lightweight decentralized mesh networking |

---

<div align="center">

## 🦙 MeshLlama

**Decentralized communication. Distributed intelligence.**

**Intelligence beyond the internet.**

[GitHub](https://github.com/bitllamatech/meshllama) •
[BitLlama](https://bitllama.app/) •
[Vrlin AI](https://vrlin.co/ai/)

Made for a world where connectivity is not guaranteed.

</div>
