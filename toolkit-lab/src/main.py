"""Entry point for the sample app."""
from utils import slugify


def main():
    # TODO: read the title from the command line
    print(slugify("Hello Toolkit"))


if __name__ == "__main__":
    main()
