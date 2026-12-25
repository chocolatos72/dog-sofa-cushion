"""Dog pretending it never touched the sofa cushion.

Entry program for the make.fun dog sofa cushion bounty: it places
the shipped square picture where the judge expects to find it. A
round cream golden retriever puppy sits proudly in the middle of
exploded sofa cushion stuffing wearing a clump of it on its head
like a wig, smiling with wide fake-innocent eyes as if the cushion
simply did that by itself and it never touched a thing.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    picture = Path(__file__).resolve().with_name("sofa.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
