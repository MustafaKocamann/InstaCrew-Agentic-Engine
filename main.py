from crew import InstagramCrew
import datetime

def run():
    inputs = {
        "current_date": datetime.datetime.now().strftime("%Y-%m-%d"),
        "instagram_description": input("Enter the page description here:"),
        "topic_of_the_week": input("Enter the topic of the week here:"),
    }
    InstagramCrew().crew().kickoff(inputs=inputs)

if __name__ == "__main__":
    run()