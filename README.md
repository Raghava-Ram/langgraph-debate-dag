# ATG Debate DAG System

A sophisticated multi-agent debate simulation where two AI personas (Scientist and Philosopher) engage in structured argumentation. The system features memory management, turn-based control, and automated judging with detailed analysis.

## 🚀 Features

- **Two AI Agents**: Scientist and Philosopher with distinct debating styles
- **Memory Management**: Tracks conversation history and maintains context
- **Automated Judging**: Evaluates arguments based on multiple criteria
- **Validation**: Ensures no repeated arguments and maintains logical flow
- **Logging**: Detailed logs of all interactions and decisions
- **DAG Architecture**: Clear data flow between components

## 📋 Requirements

- Python 3.11+
- Conda (recommended) or pip

## 🛠 Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd langgraph-debate
   ```

2. Create and activate the Conda environment:
   ```bash
   conda env create -f environment.yml
   conda activate debate_dag_env
   ```

3. (Optional) Install Graphviz for DAG visualization:
   ```bash
   # On Windows
   conda install -c conda-forge python-graphviz
   # Or download from: https://graphviz.org/download/
   ```

## 🏃‍♂️ Running the Debate

1. Start the debate:
   ```bash
   python main_fallback.py
   ```

2. When prompted, enter a debate topic or press Enter to use the default.

3. The debate will run for 8 rounds (4 per agent) and then display the judgment.

## 📊 DAG Visualization

To generate a visualization of the debate flow:

```bash
dot -Tpng dag.dot -o dag_diagram.png
```

## 📂 Project Structure

```
langgraph-debate/
├── main_fallback.py       # Main script to run the debate
├── environment.yml        # Conda environment configuration
├── dag.dot                # DAG definition for visualization
├── nodes/                 # Node implementations
│   ├── user_input_node.py # Handles user input
│   ├── agent_node.py      # Agent behavior and responses
│   ├── memory_node.py     # Conversation history and state
│   └── judge_node.py      # Debate evaluation and scoring
└── utils/
    └── logger.py          # Logging functionality
```

## 📜 Logs

All debate logs are saved to `logs/debate_log.txt` with timestamps.

## 📝 Assignment Requirements Checklist

- [x] Implement UserInputNode for topic input
- [x] Create two distinct agent personas (Scientist/Philosopher)
- [x] 8-round debate with turn management
- [x] MemoryNode for conversation history
- [x] JudgeNode with detailed evaluation
- [x] Logging system
- [x] DAG diagram
- [x] State validation

## 🤝 Contributing

Feel free to submit issues and enhancement requests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

Created for ATG Technical Assignment
