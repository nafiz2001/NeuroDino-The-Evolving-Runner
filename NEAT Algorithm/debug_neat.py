import neat
import os
import traceback

def run():
    local_dir = os.path.dirname(__file__)
    config_path = os.path.join(local_dir, 'config-feedforward.txt')
    try:
        config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                             neat.DefaultSpeciesSet, neat.DefaultStagnation,
                             config_path)
        print("Config loaded successfully!")
    except Exception as e:
        with open("error.log", "w") as f:
            f.write(str(e) + "\n\n" + traceback.format_exc())
        print(f"Error logged to error.log")
        print(f"Error: {e}")

if __name__ == "__main__":
    run()
