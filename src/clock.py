import threading
import time


resources_lock = threading.Lock()


def game_clock(basic_resources):
    """Background game clock that automatically generates resources."""
    save_counter = 0
    while True:
        with resources_lock:
            basic_resources['wood'] += 0.001
            basic_resources['stone'] += 0.0005
            basic_resources['gold'] += 0.000001

            save_counter += 1
            if save_counter >= 10000:
                save_counter = 0
        time.sleep(0.001)


def start_clock_thread(basic_resources):
    """Start the game clock daemon thread."""
    clock_thread = threading.Thread(target=game_clock, args=(basic_resources,), daemon=True)
    clock_thread.start()
    return clock_thread
