import argparse


def parse_arguments():
    parser = argparse.ArgumentParser(description="Take command line input to establish parameters for Duskers 2.0")
    parser.add_argument("seed") #choices=[str(n) for n in range(10)])
    parser.add_argument("anim_min", default=0, nargs="?")
    parser.add_argument("anim_max", default=0, nargs="?")
    parser.add_argument("locations", default="London,New_York,Brisbane,Tokyo", nargs='?')

    args = parser.parse_args()

    if int(args.anim_max) <= int(args.anim_min) != 0:
        print("Can't accept that as the max animation value in argument 3 must be larger than the value in argument 2")
        exit(0)

    return args
