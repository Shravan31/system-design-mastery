# C++ DSA environment and Codex workflow

This folder is the working area for the DSA interview track. The setup is deliberately lightweight: C++20, a local compiler, one source file per problem, and standard input/output. No framework or package manager is required.

## 1. Open the repository in Codex
1. Open GitHub repository Shravan31/system-design-mastery in Codex, or open its local clone in the Codex desktop/IDE workflow available to you.
2. Work inside 05-DSA/ for DSA exercises. Codex can inspect the prompt, edit the C++ file, run the build task/terminal command, and help investigate compiler or test failures.
3. Keep the learner in control: discuss brute force, then optimisation, then code. Do not ask Codex to reveal or generate the complete solution before attempting the problem.
4. Follow 05-DSA/AGENTS.md when Codex is working in this directory.

Codex availability and exact UI labels can vary by product surface and account. This repository setup does not itself provision a Codex cloud environment or connect your GitHub account; you still need to open/connect the repository through Codex.

## 2. Check the compiler
On macOS, Apple's Command Line Tools provide clang++. Check:

~~~bash
clang++ --version
~~~

If it is missing, install Apple's Command Line Tools:

~~~bash
xcode-select --install
~~~

On Linux, use your distribution's C++ compiler package and verify g++ --version. The commands below work with either compiler.

## 3. Compile and run a problem
From the repository root:

~~~bash
clang++ -std=c++20 -O2 -Wall -Wextra -Wshadow -pedantic 05-DSA/templates/problem.cpp -o /tmp/dsa-problem
/tmp/dsa-problem
~~~

Replace the source path with your own file, for example 05-DSA/problems/arrays/longest-stable-segment.cpp. To use GCC, replace clang++ with g++.

## 4. VS Code / Codex editor task
The repository-root .vscode/tasks.json contains a build task for the currently active C++ file. Open a .cpp file and run Terminal → Run Build Task (or the editor's build-task command). The task writes the executable beside the source file; generated binaries are ignored by Git.

If your environment does not expose VS Code tasks, run the compile command in the terminal.

## 5. Suggested folder layout
~~~text
05-DSA/
├── AGENTS.md
├── README.md
├── CODEX-SETUP.md
├── DSA-TRACKER.md
├── templates/
│   └── problem.cpp
└── problems/
    ├── arrays/
    ├── strings/
    ├── graphs/
    └── ...
~~~

Create topic subfolders as needed. Do not create empty folders just to match this illustration.

## 6. Problem workflow
1. Read the prompt and clarify input/output and constraints.
2. Write the brute-force idea and complexity in your own words before coding.
3. Identify the bottleneck and propose an optimisation.
4. State the invariant / correctness argument and complexity.
5. Implement in C++20.
6. Compile with warnings enabled.
7. Test provided examples, then add boundary, duplicate, negative, overflow, and adversarial cases where relevant.
8. Record result, time taken, hint level, and mistakes in DSA-TRACKER.md.

Use one file per problem. Keep the final implementation readable and interview-appropriate; avoid overengineering a generic framework.

## 7. Git hygiene
- Commit source code and useful notes, not binaries or IDE caches.
- Use meaningful commits such as dsa: add longest stable segment solution.
- Do not paste proprietary interview questions or confidential assessment content into a public repository.
