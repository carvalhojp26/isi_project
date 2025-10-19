import json
import random

# Portuguese universities
portuguese_unis = [
    "University of Lisbon", "University of Porto", "University of Coimbra",
    "NOVA University Lisbon", "University of Minho", "University of Aveiro",
    "ISCTE - University Institute of Lisbon", "Catholic University of Portugal",
    "University of Algarve", "University of Evora", "Polytechnic Institute of Porto",
    "Polytechnic Institute of Lisbon", "University of Beira Interior"
]

# Major US universities
us_unis = [
    "Harvard University", "Stanford University", "MIT", "UC Berkeley", "Yale University",
    "Princeton University", "Columbia University", "University of Chicago", "UPenn",
    "Cornell University", "Duke University", "Northwestern University", "Johns Hopkins",
    "Caltech", "University of Michigan", "NYU", "UCLA", "UT Austin", "UW Madison",
    "UIUC", "Georgia Tech", "UW Seattle", "Carnegie Mellon", "Brown University",
    "Vanderbilt", "Rice University", "Emory University", "USC", "UNC Chapel Hill",
    "Boston University", "Dartmouth College", "UVA", "WashU St. Louis", "Georgetown"
]

# International universities
intl_unis = [
    "University of Oxford", "University of Cambridge", "Imperial College London",
    "ETH Zurich", "University of Toronto", "McGill University", "University of Melbourne",
    "ANU", "University of Tokyo", "NUS", "Tsinghua University", "Peking University",
    "University of Hong Kong", "Seoul National University", "University of Amsterdam",
    "TU Munich", "Sorbonne University", "KU Leuven", "University of Copenhagen",
    "University of Manchester", "University of Edinburgh", "King's College London",
    "LSE", "UCL", "University of Sydney", "Monash University"
]

# Cities for generating random universities
cities = [
    "Amsterdam", "Barcelona", "Berlin", "Boston", "Brussels", "Budapest", "Buenos Aires",
    "Cairo", "Cape Town", "Chicago", "Copenhagen", "Dallas", "Delhi", "Denver", "Dublin",
    "Edinburgh", "Florence", "Frankfurt", "Geneva", "Hamburg", "Helsinki", "Hong Kong",
    "Istanbul", "Jakarta", "Lisbon", "London", "Los Angeles", "Madrid", "Melbourne",
    "Mexico City", "Miami", "Milan", "Montreal", "Moscow", "Mumbai", "Munich", "Nairobi",
    "New York", "Oslo", "Paris", "Philadelphia", "Phoenix", "Prague", "Rio de Janeiro",
    "Rome", "San Francisco", "Santiago", "São Paulo", "Seattle", "Seoul", "Shanghai",
    "Singapore", "Stockholm", "Sydney", "Taipei", "Tel Aviv", "Tokyo", "Toronto",
    "Vancouver", "Vienna", "Warsaw", "Zurich", "Athens", "Bangkok", "Bangalore",
    "Bogota", "Bologna", "Bordeaux", "Brisbane", "Bucharest", "Cambridge", "Cardiff",
    "Casablanca", "Cologne", "Canberra", "Cracow", "Dhaka", "Dresden", "Dubai",
    "Düsseldorf", "Edinburgh", "Florence", "Gothenburg", "Guadalajara", "Hanoi",
    "Havana", "Houston", "Jerusalem", "Johannesburg", "Karachi", "Kiev", "Lima",
    "Lyon", "Malmo", "Manila", "Marseille", "Monterrey", "Naples", "Nice",
    "Osaka", "Ottawa", "Perth", "Porto", "Quito", "Rotterdam", "Salvador",
    "San Diego", "Seville", "St. Petersburg", "Stuttgart", "Tallinn", "Valencia",
    "Venice", "Wellington", "Yokohama", "Zagreb"
]

types = ["State University", "Institute of Technology", "College", "Technical University",
         "Polytechnic Institute", "University", "Metropolitan University", "Academy",
         "School of Technology", "National University"]

# Generate 1000 universities
data = {}
all_unis = portuguese_unis + us_unis + intl_unis

for i in range(1000):
    clg_id = f"CLG0{i:03d}"
    
    if i < len(all_unis):
        uni_name = all_unis[i]
    else:
        rand_type = random.choice(types)
        if random.random() > 0.5:
            uni_name = f"{random.choice(cities)} {rand_type}"
        else:
            uni_name = f"University of {random.choice(cities)}"
    
    data[str(i)] = {
        "id": clg_id,
        "university": uni_name
    }

# Save to JSON file
with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Generated data.json with 1000 universities!")