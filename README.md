# AjatusNode

**AjatusNode** is the decentralized compute node for the Ajatuskumppani network. It allows users to contribute their CPU/GPU resources to the network and earn rewards in the form of `AJT` tokens.

## Features

-   **Decentralized Computing**: Share your resources and power the network.
-   **Proof-of-Contribution**: A novel mechanism for rewarding contributions.
-   **Cross-Platform**: Runs on Docker, Debian, and as a standalone CLI.
-   **Secure & Isolated**: Securely executes AI tasks in an isolated environment.

## Getting Started

### Prerequisites

-   Docker
-   Python 3.11+

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/pinnacore-ai/ajatuskumppani.git
    cd ajatuskumppani/ajatus-node
    ```
2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Usage

To start a new node, use the following command:

```bash
python cli/run.py start
```

## License

This project is licensed under the **AGPL 3.0 License**. See the [LICENSE](LICENSE) file for details.

