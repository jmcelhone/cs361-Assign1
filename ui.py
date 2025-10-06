import time
import os

while True:
    random_int = 0
    image_path = ""
    # Get user input
    command = input("Enter command. \n(G)enerate image or (E)xit program: ")
    command = command.lower()

    if command == 'e':
        break
    if command == 'g':
        # Write run to prng_service.txt
        prng_service_file = open("prng-service.txt", 'w')
        prng_service_file.write("run")
        prng_service_file.close()
        time.sleep(5)
        # Read random number from prng-service.txt
        prng_service_file = open("prng-service.txt", 'r')
        random_int = prng_service_file.read()
        prng_service_file.close()
        time.sleep(5)
        # Write random number to image-service.txt
        image_service_file = open("image-service.txt", 'w')
        image_service_file.write(str(random_int))
        image_service_file.close()
        time.sleep(5)
        # Read image path from image-service.txt
        image_service_file = open("image-service.txt", 'r')
        image_path = image_service_file.read()
        image_service_file.close()
        # Display image path
        os.system(f"timg {image_path}")
        time.sleep(1)


print("Goodbye!\n")
