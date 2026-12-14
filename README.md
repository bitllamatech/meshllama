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

[Features](#features) •
[Architecture](#architecture) •
[Installation](#installation) •
[Usage](#usage) •
[x402 Design](#x402-design) •
[Bitcoin Design](#bitcoin-design) •
[Roadmap](#roadmap)

</div>

---

## 🌍 Overview

**MeshLlama** is an open-source Python gateway that brings artificial intelligence to decentralized LoRa mesh networks through the Meshtastic protocol.

It enables users to interact with large language models, retrieve information and perform internet-assisted searches using radio communication — without requiring direct access to the internet, Wi-Fi or cellular networks.

By connecting radio networks with local and remote AI models, MeshLlama creates an alternative information layer that can operate independently of traditional communication infrastructure.

> Artificial intelligence should be accessible wherever radio waves can reach.

<a id="features"></a>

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

<a id="architecture"></a>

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

<a id="installation"></a>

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

<a id="usage"></a>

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

### Commands (implementation status must be verified)

| Command | Description |
| :--- | :--- |
| `Your question` | Generate an AI response |
| `/search <query>` | Perform an internet-assisted AI search |
| `/ping` | Planned gateway availability check |
| `/status` | Planned gateway status check |
| `/help` | Planned command listing |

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

Fully offline AI operation requires a powered gateway and a locally available AI model.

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
    S-->>G: Service result and payment status
    G-->>M: Compact response
    M-->>U: Service result
```

Potential services include AI inference, translation, weather information, market data, blockchain queries, distributed computing and other low-bandwidth APIs.

The gateway will translate compact radio requests into standard HTTP requests and relay payment requirements and service responses back to the user. Payment authorizations will use the assets and networks supported by the selected x402 provider. Bitcoin and Lightning integrations are separate planned payment mechanisms, not assumed native x402 capabilities.

<a id="x402-design"></a>

### x402 over Meshtastic — Protocol Design (Proposed)

The proposed MeshLlama Radio Service Protocol (MRSP) transports compact service requests and payment authorizations over Meshtastic. It is an application-layer adapter, not a modification of Meshtastic or the x402 standard.

#### Components

| Component | Responsibility |
| :--- | :--- |
| Client / wallet | Discover services, approve spending, sign payment authorizations locally and reconstruct responses |
| Meshtastic mesh | Relay compact binary application messages over LoRa |
| MeshLlama gateway | Reassemble packets, translate service IDs into HTTP endpoints, proxy x402 challenges and return results |
| x402 provider | Define payment requirements, verify payment and deliver the requested service |
| Facilitator / blockchain | Verify and settle payments according to the provider's supported scheme and network |

#### End-to-end payment flow

```mermaid
sequenceDiagram
    participant C as Offline Client / Wallet
    participant M as Meshtastic Mesh
    participant G as MeshLlama Gateway
    participant S as x402 SaaS
    participant F as Facilitator / Blockchain
    C->>M: REQUEST (request_id, service_id, arguments)
    M->>G: Relay request fragments
    G->>S: HTTPS request
    S-->>G: HTTP 402 + PAYMENT-REQUIRED
    G-->>M: QUOTE (payment requirements, expiry)
    M-->>C: Relay quote fragments
    Note over C: Verify recipient, asset, amount and network, then approve and sign locally
    C->>M: PAYMENT (request_id, signed authorization)
    M->>G: Relay payment fragments
    G->>S: Retry HTTP request + PAYMENT-SIGNATURE
    S->>F: Verify / settle according to scheme
    F-->>S: Settlement outcome
    S-->>G: Service result + PAYMENT-RESPONSE when available
    G-->>M: RESULT / RECEIPT fragments
    M-->>C: Service result and payment status
```

The gateway handles standard x402 v2 HTTP headers and preserves the exact resource and payment requirements. A failed or ambiguous paid request must not automatically trigger a new authorization. The radio client receives a losslessly encoded representation of the payment requirements needed to construct a valid authorization. The gateway reconstructs the provider-compatible payment payload; it must not change signed fields. Version-specific adapters may be added for other x402 versions.

#### Radio message types

| Type | Payload / purpose |
| :--- | :--- |
| DISCOVER | Request available services and supported payment schemes |
| CATALOG | Service IDs, descriptions, supported networks and indicative prices |
| REQUEST | Unique request ID, service ID and compact arguments |
| QUOTE | Quote ID, exact payment requirements, request binding and expiry |
| PAYMENT | Quote ID and scheme-specific signed payment authorization |
| RESULT | Service output, application status and optional receipt reference |
| RECEIPT | Payment status, settlement reference when available |
| ACK / NACK | Confirm received fragments or request missing fragments |
| STATUS | Recover the state of an existing request without initiating another payment |
| ERROR | Invalid quote, expired authorization, unavailable service or other failure |

#### Compact packet format

A proposed binary frame uses network byte order and fits within MeshLlama's existing 180-byte application fragment target:

| Field | Size |
| :--- | ---: |
| Protocol version | 1 byte |
| Message type | 1 byte |
| Request ID | 16 bytes |
| Fragment index | 2 bytes |
| Fragment count | 2 bytes |
| Flags | 1 byte |
| Payload | Up to 157 bytes |
| Total | Up to 180 bytes |

Payloads can use CBOR with optional compression and negotiated dictionaries. Use a dedicated binary application port supported by both clients; do not send binary frames as ordinary text messages. Signatures, nonces, addresses and payment requirements must be preserved exactly. Authentication tags and any additional envelope metadata consume part of the payload budget. Actual limits must be tested against Meshtastic firmware, encryption and routing overhead. Large requests require fragmentation, bounded reassembly, selective retransmission and rate limiting.

#### Example: paid AI inference

```text
CLIENT  > /service ai.ask "Explain photosynthesis"
GATEWAY < QUOTE: 0.001 USDC | Base | approval required
CLIENT  > Approve and sign locally
CLIENT  > PAYMENT: <signed authorization fragments>
GATEWAY < RESULT: Plants convert light, water and CO2 into sugars and oxygen.
GATEWAY < RECEIPT: settled | <transaction reference>
```

This is an illustrative client interface and price, not an implemented command or a live quote. A companion wallet application connected to a Meshtastic device via Bluetooth or USB would handle signing and binary transport; an ordinary Meshtastic text client alone is insufficient for non-custodial signing.

#### Security and reliability

- Keep private keys on the client. Never transmit seed phrases or private keys over radio.
- Authenticate service catalogs and quotes using trusted provider or gateway keys; use application-layer authenticated encryption for sensitive messages.
- Bind the approved quote to the request ID, service, arguments, recipient, amount, asset, network and expiry. Standard payment signatures do not necessarily bind the service arguments; enforce that binding separately at the application layer.
- Enforce wallet spending limits, trusted recipients, authorization expiry and replay protection.
- Persist request state and deduplicate retries. Use provider idempotency support where available; after an ambiguous failure, query payment and service status rather than automatically paying again.
- Distinguish radio delivery, payment verification, settlement and service completion. A Meshtastic ACK is not proof of payment.
- Use allowlisted HTTP endpoints, response size limits and duty-cycle-aware scheduling. Do not expose an unrestricted HTTP proxy over the mesh.

#### Connectivity model

The client does not need IP connectivity. The gateway needs access to the remote SaaS provider and its payment infrastructure, potentially through Starlink or another backhaul. Local services may run without internet, but fully disconnected operation cannot guarantee on-chain settlement. Queued authorizations must be checked for expiry before submission; expired authorizations require renewed approval.

Bitcoin and Lightning remain separate payment integrations unless an explicitly supported x402 scheme provides them. The initial proposed MVP targets an x402 exact-payment stablecoin scheme on a supported network, followed by service discovery, additional schemes and autonomous agent payments.

<a id="bitcoin-design"></a>

### Bitcoin over Meshtastic — Transaction Protocol Design (Proposed)

MeshLlama will act as a non-custodial Bitcoin transaction relay. A user without internet access can construct and sign a transaction locally, transmit its serialized bytes over Meshtastic, and receive broadcast and confirmation updates from a connected gateway.

#### Architecture and transaction lifecycle

```mermaid
sequenceDiagram
    participant W as Offline Bitcoin Wallet
    participant M as Meshtastic Mesh
    participant G as MeshLlama Gateway
    participant B as Bitcoin Core
    W->>M: Request UTXOs and fee estimate
    M->>G: Relay query
    G->>B: Query indexed UTXOs and estimate fees
    B-->>G: UTXOs and fee data
    G-->>M: Compact wallet data
    M-->>W: UTXOs and fee estimate
    Note over W: Verify outputs and fees, then sign locally
    W->>M: Signed raw transaction fragments
    M->>G: Relay fragments
    G->>B: testmempoolaccept then sendrawtransaction
    B-->>G: Acceptance or rejection
    G-->>M: Transaction ID and status
    M-->>W: Broadcast receipt
    Note over B: Transaction may be mined later
    W->>M: Request confirmation status
    M->>G: Status query
    G->>B: Check transaction and active chain
    B-->>G: Confirmation count
    G-->>M: Status update
    M-->>W: Confirmation count
```

1. The wallet obtains candidate UTXOs and fee estimates from its local cache or a gateway. The gateway needs a wallet or address index for address-based queries; Bitcoin Core does not provide a general address index by default. Gateway-supplied data must be treated as untrusted unless independently verified.
2. The wallet constructs the transaction, verifies recipient addresses, amounts, change and fees, and signs it locally. A PSBT may be used internally for hardware-wallet signing; only the finalized raw transaction needs to cross the radio network.
3. MeshLlama fragments the signed transaction into compact binary packets, reassembles them at the gateway and checks integrity.
4. The gateway validates the transaction against its Bitcoin Core node and broadcasts it using `sendrawtransaction` if validation succeeds over a private RPC connection.
5. The gateway returns the transaction ID and broadcast status. Subsequent queries report confirmations and possible chain reorganizations.

#### Radio message types

| Message | Purpose |
| :--- | :--- |
| `BTC_UTXO_QUERY` / `BTC_UTXO_RESULT` | Retrieve spendable outputs and previous-output data |
| `BTC_FEE_QUERY` / `BTC_FEE_RESULT` | Obtain fee estimates in sat/vB |
| `BTC_TX_SUBMIT` | Transfer finalized signed transaction bytes |
| `BTC_TX_ACK` / `BTC_TX_NACK` | Acknowledge complete reassembly or request missing fragments |
| `BTC_TX_STATUS` | Query transaction state by request ID or txid |
| `BTC_TX_RECEIPT` | Return txid, state and confirmation count |
| `BTC_ERROR` | Report validation, broadcast or connectivity errors |

#### Compact binary transport

Reuse the proposed MRSP frame with its 23-byte header and 180-byte application fragment target. Up to 157 bytes remain per fragment before authentication and additional metadata. Transmit raw transaction bytes rather than hexadecimal text, which doubles the data size.

| Serialized transaction size | Minimum fragments (157-byte payload) |
| :--- | ---: |
| 200 bytes | 2 |
| 250 bytes | 2 |
| 500 bytes | 4 |
| 1,000 bytes | 7 |

These are theoretical lower bounds, excluding authentication tags, transaction manifests and retransmissions. Actual serialized size depends on input/output types and counts; serialized bytes are not the same as virtual bytes (vB) used for fee calculation.

Use a transaction manifest containing the network identifier, total byte length and SHA-256 digest of the complete serialized transaction. Apply bounded reassembly, selective retransmission, authenticated envelopes, duplicate detection and duty-cycle-aware scheduling. Do not rely on radio delivery acknowledgements as proof of blockchain settlement.

#### Transaction states

| State | Meaning |
| :--- | :--- |
| `QUEUED` | Stored for later broadcast; not settled |
| `RECEIVED` | Complete transaction received by gateway |
| `BROADCAST` | Accepted into the gateway node’s mempool or already known as unconfirmed; peer propagation is not guaranteed |
| `CONFIRMED` | Included in the active chain; report confirmation count |
| `REJECTED` | Validation or mempool policy failure |
| `UNKNOWN` | Current status cannot be established |

Transactions may be evicted, replaced or reorganized. A broadcast receipt is not a payment guarantee. Merchants should choose their own confirmation policy and never interpret queued transactions as final payments.

#### Connectivity, security and privacy

- Private keys and seed phrases never leave the wallet. The gateway cannot change signed outputs without invalidating the signatures when standard SIGHASH_ALL or equivalent signing semantics are used.
- Use authenticated gateway responses and encrypted application messages where permitted; shared mesh channel encryption alone does not establish gateway identity.
- Deduplicate by request ID and transaction identity, and safely handle already-known transactions. Never automatically create a second payment when an acknowledgement is lost.
- A gateway can censor, delay or misreport transactions; optional independent gateways and SPV proofs against a verified header chain can reduce trust. Merkle inclusion proofs alone do not prove an output is unspent.
- Gateways may learn wallet addresses and associate them with radio identities. Minimize address queries and retained metadata.
- When disconnected, store signed transactions in a bounded persistent queue and revalidate inputs and fees before broadcast. A queued transaction can become invalid if inputs are spent elsewhere.
- Internet or bidirectional satellite backhaul (such as Starlink) can connect a gateway to Bitcoin peers. A receive-only satellite feed cannot broadcast transactions by itself.
- If every gateway is disconnected, the mesh can transport signed transactions but cannot guarantee global double-spend prevention or settlement.

#### Implementation milestones

- [ ] Binary transaction transport and selective retransmission
- [ ] Offline wallet integration and local signing
- [ ] Bitcoin Core RPC adapter with protected credentials
- [ ] UTXO and fee query support
- [ ] Persistent transaction queue and idempotent broadcast
- [ ] Authenticated receipts and confirmation tracking
- [ ] Regtest and signet end-to-end testing before mainnet deployment
- [ ] Optional independent gateway verification and SPV support

Lightning remains a separate future integration requiring its own channel, liquidity and connectivity design. This protocol is proposed, not implemented or tested.

### Connectivity and settlement

| Service | User internet | Gateway connectivity |
| :--- | :---: | :--- |
| Local SaaS / AI | ❌ | Not required |
| Remote SaaS / x402 | ❌ | Internet or satellite backhaul |
| Bitcoin transaction submission | ❌ | Blockchain connectivity for broadcast |
| Lightning payments | ❌ | Connectivity to the Lightning network |
| Deferred transaction relay | ❌ | Required eventually for settlement |

A fully disconnected mesh can transport signed transactions and payment intents, but cannot independently guarantee blockchain settlement or access remote SaaS providers. These features are proposed and are not yet implemented.

<a id="roadmap"></a>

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
