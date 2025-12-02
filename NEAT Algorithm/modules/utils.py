import os
import neat

class CheckpointCleaner(neat.reporting.BaseReporter):
    def end_generation(self, config, population, species_set):
        checkpoint_files = [f for f in os.listdir('.') if f.startswith('neat-checkpoint-')]
        if len(checkpoint_files) > 1:
            checkpoint_files.sort(key=lambda x: int(x.split('-')[-1]))
            # Keep only the last one
            for f in checkpoint_files[:-1]:
                try:
                    os.remove(f)
                except:
                    pass

def update_config_file(config_path, pop_size):
    with open(config_path, 'r') as f:
        lines = f.readlines()
    
    with open(config_path, 'w') as f:
        for line in lines:
            if line.strip().startswith('pop_size'):
                f.write(f'pop_size              = {pop_size}\n')
            else:
                f.write(line)

def get_current_pop_size(config_path):
    with open(config_path, 'r') as f:
        for line in f:
            if line.strip().startswith('pop_size'):
                try:
                    return int(line.split('=')[1].strip())
                except:
                    return 50
    return 50
