run:
  docker run -it --rm --mount type=bind,source="$(pwd)",target=/home/computer-vision -p 8888:8888 opencvcourses/opencv:440
