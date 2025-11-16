import requests

# Retrieve all events functionality
teamName = input("Please Enter a Team Name: ")
# API setup
API_KEY = "BF976AYISzL61BdZ73Jx3tgTJXeUmUU1XOa85wO9IxwVlpqMGOObc87WsXhSi7fu"
headers = {"X-TBA-Auth-Key": API_KEY}


def getTeamEvents(name):
    BASE_URL = f"https://www.thebluealliance.com/api/v3/team/{name}/events/2023"
    response = requests.get(BASE_URL, headers=headers)
    return response.json()


def getOtherTeams():
    eventsList = []
    allTeams = list()
    uniqueTeams = set()
    for event in getTeamEvents(teamName):
        eventsList.append(event["key"])

    for e in eventsList:
        BASE_URL = f"https://www.thebluealliance.com/api/v3/event/{e}/teams"
        response = requests.get(BASE_URL, headers=headers)
        allTeams = response.json()
        for team in allTeams:
            uniqueTeams.add(team["key"])
    allTeams = list(uniqueTeams)
    return allTeams

def displayInfo():
    countries = set()
    states = set()
    cities = set()
    names = set()
    nicknames = set()
    print("-----------------------Teams---------------------")
    for tKey in set(getOtherTeams()):
        BASE_URL = f"https://www.thebluealliance.com/api/v3/team/{tKey}"
        response = requests.get(BASE_URL, headers=headers)
        countries.add(response.json()["country"])
        states.add(response.json()["state_prov"])
        cities.add(response.json()["city"])
        names.add(response.json()["name"])
        nicknames.add(response.json()["nickname"])
        print(tKey)

    print("-----------------------Names---------------------")
    for name in sorted(names):
        print(name)

    print("-----------------------Nicknames---------------------")
    for nname in sorted(nicknames):
        print(nname)
    print("-----------------------Countries---------------------")
    for country in sorted(countries):
        print(country)
    print("-----------------------Cities---------------------")
    for city in sorted(cities):
        print(city)
    print("-----------------------States---------------------")
    for state in sorted(states):
        print(state)






# Fetching response from API
displayInfo()
