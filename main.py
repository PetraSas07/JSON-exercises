import json

with open("example.json") as example:
    exampleJson = json.load(example)

# Turning a dict into a JSON
pythonData = {"apple" : "green", "pear" : "yellow", "orange" : "orange"}
jsonData = json.dumps(pythonData)

# Access values from a JSON
sampleJson = """{"math" : "one", "literature" : "two", "chemistry" : "three"}"""
pyData = json.loads(sampleJson)

with open("example.json", "r+") as example:
    data = list(json.load(example))
    data.append(pyData)
    json.dump(data, example)

def main():
    print(exampleJson)
    print(jsonData)
    print(pyData["literature"])


if __name__ == "__main__":
    main()
