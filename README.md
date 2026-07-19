# MediCare Assistant — MCP Server

A demo Model Context Protocol (MCP) server built with Python and FastMCP, simulating a small medical records system. Built as a learning project to understand how MCP tools connect an AI assistant to real backend logic.

## Features

- **Patient Records** — add, view, and list patients
- **BMI Calculator** — calculate BMI and health category from weight/height
- **Appointment Scheduler** — book and view patient appointments
- **Symptom Logger** — log and view a patient's symptom history (tracking only, not diagnosis)

Data persists across restarts using a local JSON file.

## Tech Stack

- Python 3.11
- [MCP Python SDK](https://modelcontextprotocol.io) (`mcp[cli]`)

## Setup

\`\`\`bash
git clone <your-repo-url>
cd medi_mcp_server
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
mcp dev medi_server.py
\`\`\`

Then open the MCP Inspector in your browser and connect using your Python path.

## Future Improvements

- Migrate from JSON file storage to SQLite for safer, queryable data
- Add input validation for edge cases
- Connect to a real AI client (Claude Desktop) for natural language interaction

## Disclaimer

This is a learning/demo project only. It is not intended for real medical use, diagnosis, or storage of real patient data.