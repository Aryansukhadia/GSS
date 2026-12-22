"""Fixed site content: shop items, the squad and past results.

Upcoming matches live in the database and are edited in the admin.
"""

# "code" is the item code saved with each merchandise order.
PRODUCTS = [
    {'code': 1, 'name': 'Mug', 'price': 199, 'image': 'p1.jpeg'},
    {'code': 2, 'name': 'Key chain', 'price': 129, 'image': 'p2.jpeg'},
    {'code': 3, 'name': 'Black T-shirt', 'price': 320, 'image': 'p3.jpeg'},
    {'code': 4, 'name': 'Hoodie', 'price': 1000, 'image': 'p4.jpeg'},
    {'code': 5, 'name': 'Red full-sleeve T-shirt', 'price': 599, 'image': 'p5.jpeg'},
    {'code': 6, 'name': 'Classic pullover hoodie', 'price': 1299, 'image': 'p6.jpeg'},
]

SQUAD = [
    {'name': 'Oliver Wood', 'role': 'Captain', 'image': 'Oliver.jpeg',
     'bio': "A passionate, dedicated player who is always looking for ways to improve the team. "
            "A perfectionist who can be demanding, but a loyal and supportive friend."},
    {'name': 'Harry Potter', 'role': 'Seeker', 'image': 'Harry.jpeg',
     'bio': "The youngest Seeker on the team, with a natural knack for finding the Snitch. "
            "Brave, determined and always willing to put everything on the line."},
    {'name': 'Ron Weasley', 'role': 'Keeper', 'image': 'Ron.jpeg',
     'bio': "A loyal friend who is always there for his teammates, "
            "and who gives his all in front of the hoops."},
    {'name': 'Fred & George Weasley', 'role': 'Beaters', 'image': 'Fred&George.jpeg',
     'bio': "Mischievous, prank-loving twins who are always looking for a laugh. "
            "Skilled players who never mind taking a risk."},
    {'name': 'Katie Bell', 'role': 'Chaser', 'image': 'KatieBell.jpeg',
     'bio': "A skilled, accurate player who is always looking to score, "
            "and who isn't afraid to put herself in danger."},
]

# Scorecard rows: player, goals, assists, saves.
RESULTS = [
    {
        'date': 'July 1, 2023', 'venue': 'Quidditch Stadium A',
        'opponent': 'Hufflepuff', 'us': 170, 'them': 150,
        'scorecard': [
            ('Harry Potter', 5, 3, 2),
            ('George Weasley', 3, 1, 4),
            ('Fred Weasley', 3, 2, 0),
            ('Oliver Wood', 1, 2, 0),
            ('Alicia Spinnet', 1, 6, 1),
            ('Katie Bell', 2, 5, 8),
        ],
    },
    {
        'date': 'July 8, 2023', 'venue': 'Quidditch Stadium C',
        'opponent': 'Ravenclaw', 'us': 120, 'them': 100,
        'scorecard': [
            ('Harry Potter', 1, 3, 2),
            ('George Weasley', 2, 1, 6),
            ('Fred Weasley', 7, 9, 2),
            ('Oliver Wood', 3, 8, 7),
            ('Alicia Spinnet', 1, 9, 3),
            ('Katie Bell', 2, 3, 4),
        ],
    },
    {
        'date': 'July 15, 2023', 'venue': 'Quidditch Stadium A',
        'opponent': 'Slytherin', 'us': 130, 'them': 110,
        'scorecard': [
            ('Harry Potter', 8, 7, 7),
            ('George Weasley', 3, 1, 7),
            ('Fred Weasley', 0, 2, 0),
            ('Oliver Wood', 4, 5, 6),
            ('Alicia Spinnet', 4, 7, 5),
            ('Katie Bell', 3, 6, 0),
        ],
    },
    {
        'date': 'July 22, 2023', 'venue': 'Quidditch Stadium B',
        'opponent': 'Durmstrang', 'us': 160, 'them': 140,
        'scorecard': [
            ('Harry Potter', 5, 1, 7),
            ('George Weasley', 8, 3, 0),
            ('Fred Weasley', 1, 8, 5),
            ('Oliver Wood', 9, 4, 3),
            ('Alicia Spinnet', 0, 9, 1),
            ('Katie Bell', 2, 1, 4),
        ],
    },
    {
        'date': 'July 29, 2023', 'venue': 'Quidditch Stadium A',
        'opponent': 'Beauxbatons', 'us': 150, 'them': 130,
        'scorecard': [
            ('Harry Potter', 9, 8, 0),
            ('George Weasley', 1, 5, 9),
            ('Fred Weasley', 2, 7, 2),
            ('Oliver Wood', 2, 8, 4),
            ('Alicia Spinnet', 9, 6, 6),
            ('Katie Bell', 3, 0, 8),
        ],
    },
]
