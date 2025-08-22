# 🦙 Local Llama-3 Tool Use with Docker

This Streamlit app demonstrates function calling with the local Llama3 model using Ollama. It allows users to interact with an AI assistant that can access specific tools based on user selection. This version is containerized with Docker.

## How to get Started?

### Prerequisites

*   [Docker](https://docs.docker.com/get-docker/) installed on your machine.
*   [Ollama](https://ollama.ai/) installed and running with the `llama3` model pulled.

### Build and Run the Docker Container

1.  **Build the Docker image:**

    Open a terminal in this directory (`advanced_tools_frameworks/local_llama3.1_tool_use/`) and run the following command:

    ```bash
    docker build -t llama3-tool-use .
    ```

2.  **Run the Docker container:**

    ```bash
    docker run -it -p 8501:8501 llama3-tool-use
    ```

3.  **Enter your API Key:**

    The container will prompt you to enter your `SERPAPI_API_KEY`. Paste your key and press Enter.

4.  **Access the application:**

    Open your web browser and go to [http://localhost:8501](http://localhost:8501).

## How it Works?

1.  **Tool Selection:** Users can select which tools (YFinance and/or SerpAPI) they want the assistant to use via checkboxes in the sidebar.

2.  **Assistant Initialization:** The app initializes or updates the assistant based on the selected tools.

3.  **Chat Interface:** Users can ask questions through a chat input, and the assistant responds using the enabled tools.

4.  **Real-time Response:** The assistant's response is displayed in real-time, with a typing indicator.

5.  **Tool Usage Display:** The app shows which tools are currently enabled in the sidebar.