from pyspark.sql import SparkSession, DataFrame
import os
from dotenv import load_dotenv
import json
import src.getVedioCategories as gvc

with open("config.json", "r") as f:
    config = json.load(f)
    


load_dotenv()

def main():
    print(config['vedios'])
    gvc.getVedioCategories({})



if __name__ == '__main__':
    main()