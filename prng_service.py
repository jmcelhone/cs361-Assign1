import random
import time

print("Running psuedo random number generator service")

random_int = 0

while True:
    # Read 'run' from prng-service.txt
    prng_service_file = open("prng-service.txt", 'r+')
    if prng_service_file.read() == "run":
        time.sleep(3)
        # Generate random integer and write to prng-service.txt after clearing it
        random_int = random.randint(0, 9999)
        prng_service_file.seek(0)
        prng_service_file.truncate(0)
        prng_service_file.write(str(random_int))

    prng_service_file.close()
    time.sleep(2)