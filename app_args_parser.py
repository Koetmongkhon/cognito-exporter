import argparse


def get_running_args():
    # build running args parser
    parser = argparse.ArgumentParser()

    parser.add_argument("-m", "--method", default="exports")
    parser.add_argument("-o", "--output", default="./output/output.csv")
    return parser.parse_args()
