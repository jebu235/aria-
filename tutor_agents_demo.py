import os

# We mock the crewai framework to show how it would look structurally,
# as actually running crewai requires setting up API keys, LLMs, and dependencies.
# In a real project, you would run: pip install crewai langchain-openai

class Agent:
    def __init__(self, role, goal, backstory, verbose=True, allow_delegation=False):
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.verbose = verbose
        self.allow_delegation = allow_delegation

class Task:
    def __init__(self, description, expected_output, agent):
        self.description = description
        self.expected_output = expected_output
        self.agent = agent

class Crew:
    def __init__(self, agents, tasks, verbose=True):
        self.agents = agents
        self.tasks = tasks
        self.verbose = verbose

    def kickoff(self, inputs):
        print("\n" + "="*50)
        print(f"🚀 KICKING OFF THE CREW FOR TOPIC: {inputs.get('topic')}")
        print("="*50 + "\n")

        for task in self.tasks:
            print(f"[{task.agent.role} is working...]")
            print(f"Task: {task.description}\n")
            # In a real framework, the LLM generates the output here.
            # We mock the output for demonstration purposes.

        print("\n✅ CREW FINISHED SUCCESSFULLY.\n")
        return "Mocked result: The user has successfully completed the lesson on " + inputs.get('topic')

def main():
    print("Initializing Programming Tutor AI Agents Demo (CrewAI Structure)...\n")

    # 1. Define the Agents
    curriculum_director = Agent(
        role="Curriculum Director",
        goal="Design and adapt a structured programming roadmap.",
        backstory="An expert educational planner who assesses the user's level and decides what topics they should learn next.",
        verbose=True,
        allow_delegation=True
    )

    instructor = Agent(
        role="Instructor",
        goal="Explain programming concepts clearly with analogies and code examples.",
        backstory="A patient computer science teacher who breaks down complex jargon into digestible theoretical knowledge.",
        verbose=True,
        allow_delegation=False
    )

    coding_mentor = Agent(
        role="Coding Mentor",
        goal="Provide practical exercises and review user code.",
        backstory="A senior software engineer focused on practical application, code quality, and debugging best practices.",
        verbose=True,
        allow_delegation=False
    )

    evaluator = Agent(
        role="Evaluator",
        goal="Assess the user's knowledge through quizzes and challenges.",
        backstory="A rigorous assessor who ensures true mastery before allowing the user to progress.",
        verbose=True,
        allow_delegation=False
    )

    # 2. Define the Tasks for a specific learning module
    plan_task = Task(
        description="Assess the user's current knowledge and create a lesson plan for learning {topic}.",
        expected_output="A structured syllabus for the topic.",
        agent=curriculum_director
    )

    teach_task = Task(
        description="Explain {topic} using simple analogies and provide a clear, commented Python code example.",
        expected_output="A clear explanation and theoretical background of the concept with code.",
        agent=instructor
    )

    practice_task = Task(
        description="Provide a hands-on exercise for {topic} and give feedback on a mock user submission.",
        expected_output="A coding challenge and constructive feedback.",
        agent=coding_mentor
    )

    evaluate_task = Task(
        description="Generate a short 3-question quiz to test the user's understanding of {topic}.",
        expected_output="A graded quiz determining if the user passes to the next level.",
        agent=evaluator
    )

    # 3. Create the Crew
    tutor_crew = Crew(
        agents=[curriculum_director, instructor, coding_mentor, evaluator],
        tasks=[plan_task, teach_task, practice_task, evaluate_task],
        verbose=2
    )

    # 4. Kickoff the process with an example topic
    result = tutor_crew.kickoff(inputs={'topic': 'Python Loops'})

    print("FINAL RESULT OF THE AGENT WORKFLOW:")
    print(result)

if __name__ == "__main__":
    main()
