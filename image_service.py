import time

print("Running image service")

random_int = ""
image_path = ""

while True:
    # read random int from image-service.txt
    image_service_file = open("image-service.txt", 'r+')
    random_int = image_service_file.read()
    # use it to pick a random image and write to image-service.txt
    if random_int.isnumeric():
        time.sleep(3)
        image_int = str(int(random_int) % 5)
        image_path = f"./images/{image_int}.jpg"
        image_service_file.seek(0)
        image_service_file.truncate()
        image_service_file.write(image_path)

    image_service_file.close()
    time.sleep(1)