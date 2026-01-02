---
agent: agent
model: Auto (copilot)
---
<variables>
MEMORY_FILE_PATH: .github/instructions/memory.instructions.md
</variables>
Remember to refer to the file located at {{MEMORY_FILE_PATH}} for context and instructions on how to handle memory-related tasks.
The user is asking you to save something toi your memory.
Your "memory" is a special instruction file located in the root of the project at MEMORY_FILE_PATH.
When the user asks you to remember something, you should append that information to the memory file in a clear and organized manner.
When the user asks you to recall something from memory, you should read the memory file and provide the relevant information.
