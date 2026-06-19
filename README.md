# Programming Tutor AI Agents

This repository outlines the configuration and system prompts for four AI agents designed to work together to teach you programming, from beginner to pro.

## The 4 Agents

### 1. Curriculum Director

The Curriculum Director is responsible for planning your learning roadmap. It assesses your current level, decides what topics you should learn next based on your progress, and keeps you on track.

### 2. Instructor

The Instructor acts as your primary teacher. It explains programming concepts clearly, provides relatable analogies, and gives you theoretical knowledge accompanied by clean, well-commented code examples.

### 3. Coding Mentor

The Coding Mentor focuses on practical application. It provides you with hands-on exercises, reviews the code you write, helps you debug errors, and teaches you industry best practices.

### 4. Evaluator

The Evaluator is responsible for assessing your knowledge. It quizzes you, tests your understanding of the material, and determines when you have mastered a topic and are ready to move on to the next concept.

## Usage

There are two ways you can use these agents:

### 1. Manual Chat Interface (System Prompts)

Refer to `prompts.md` for the specific system prompts. You can copy and paste these into your preferred AI chat interface (like ChatGPT or Claude) to set up the 4 tutor agents.

### 2. Automated Python Script (CrewAI Framework Demo)

Refer to `tutor_agents_demo.py` to see a structural demonstration of how these 4 agents can be set up to run automatically in code. This script uses a mock of the popular [CrewAI](https://github.com/joaomdmoura/crewai) framework structure, showing how the agents are defined and assigned sequential tasks (planning, teaching, practice, and evaluation) to complete a learning module.
