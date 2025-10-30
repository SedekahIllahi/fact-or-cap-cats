import random
import requests

class FactGenerator:
    def __init__(self):
        self.api_url = "https://catfact.ninja/fact"
        self.fake_facts = [
            "A cat's purr is a low-frequency broadcast to control human minds.",
            "Cats are actually tiny lions that just forgot how to roar.",
            "If a cat stares at a wall for more than 5 minutes, it's downloading an update from the mothership.",
            "Cats secretly hold the patent for the 'loaf' position.",
            "The 'mrrp' sound is a cat's way of saying 'permission to land on lap?'",
            "Cats have 10 lives. They use the first one for practice.",
            "Whiskers are actually 5G antennas used to communicate with other cats.",
            "The ancient Egyptians worshipped cats because the cats told them to.",
            "Catnip is illegal in 14 different cat dimensions for being a gateway drug.",
            "A group of cats is called a 'conspiracy,' and they meet at 3 AM to plot.",
            "Cats can see ghosts, but they just don't care enough to react.",
            "Sleeping 20 hours a day is how cats charge their internal laser eyes."
        ]

    def get_real_fact(self):    # Get real fact from API
        try:
            response = requests.get(self.api_url)
            response.raise_for_status()  # Raises an error for bad responses
            fact_text = response.json().get('fact')
            if fact_text:
                return {"fact": fact_text, "isReal": True}
        except requests.RequestException as e:
            print(f"API Error: {e}. Falling back to a fake fact.")
            # If the API fails, just give a fake fact so the app doesn't break
            return self.get_fake_fact()

    def get_fake_fact(self):    # Get fake fact from predefined list
        fact_text = random.choice(self.fake_facts)
        return {"fact": fact_text, "isReal": False}

    def get_random_fact(self):
        # 50/50 chance to get a real or fake fact
        if random.random() > 0.5:
            return self.get_real_fact()
        else:
            return self.get_fake_fact()