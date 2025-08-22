#!/bin/bash

# Prompt the user for their SerpAPI API key
echo "Please enter your SerpAPI API key:"
read SERPAPI_API_KEY

# Export the API key as an environment variable
export SERPAPI_API_KEY

# Run the Streamlit application
streamlit run llama3_tool_use.py --server.port 8501 --server.address 0.0.0.0
