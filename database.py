import sqlite3
import os

def init_db():
    """Initialize the database with tables and sample data"""
    conn = sqlite3.connect('minerals.db')
    cursor = conn.cursor()
    
    # Create minerals table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS minerals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL,
            color TEXT NOT NULL,
            hardness REAL NOT NULL,
            description TEXT NOT NULL,
            location TEXT NOT NULL,
            image_path TEXT NOT NULL,
            chemical_formula TEXT,
            crystal_system TEXT,
            luster TEXT,
            streak TEXT
        )
    ''')
    
    # Sample mineral data
    sample_minerals = [
        ('Quartz', 'Igneous', 'Clear/White', 7.0, 
         'Quartz is one of the most common minerals on Earth. It is a hard, crystalline mineral composed of silicon and oxygen atoms.',
         'Worldwide', 'quartz.jpg', 'SiO2', 'Hexagonal', 'Vitreous', 'White'),
        
        ('Feldspar', 'Igneous', 'Pink/White', 6.0,
         'Feldspar is a group of rock-forming minerals that make up about 60% of the Earth\'s crust.',
         'Worldwide', 'feldspar.jpg', 'KAlSi3O8', 'Triclinic', 'Vitreous', 'White'),
        
        ('Mica', 'Metamorphic', 'Black/Brown', 2.5,
         'Mica is a group of minerals known for their perfect cleavage and ability to split into thin sheets.',
         'Worldwide', 'mica.jpg', 'KAl2(AlSi3O10)(F,OH)2', 'Monoclinic', 'Pearly', 'White'),
        
        ('Calcite', 'Sedimentary', 'White/Colorless', 3.0,
         'Calcite is a carbonate mineral and the most stable polymorph of calcium carbonate.',
         'Worldwide', 'calcite.jpg', 'CaCO3', 'Trigonal', 'Vitreous', 'White'),
        
        ('Pyrite', 'Metamorphic', 'Brass-yellow', 6.5,
         'Pyrite, also known as fool\'s gold, is an iron sulfide mineral with a metallic luster.',
         'Worldwide', 'pyrite.jpg', 'FeS2', 'Cubic', 'Metallic', 'Greenish-black'),
        
        ('Amethyst', 'Igneous', 'Purple', 7.0,
         'Amethyst is a violet variety of quartz. The color comes from irradiation and iron impurities.',
         'Brazil, Uruguay, Zambia', 'amethyst.jpg', 'SiO2', 'Hexagonal', 'Vitreous', 'White'),
        
        ('Granite', 'Igneous', 'Gray/Pink', 6.5,
         'Granite is a coarse-grained igneous rock composed mainly of quartz, feldspar, and mica.',
         'Worldwide', 'granite.jpg', 'Complex', 'N/A', 'Dull', 'N/A'),
        
        ('Marble', 'Metamorphic', 'White/Various', 3.0,
         'Marble is a metamorphic rock composed of recrystallized carbonate minerals.',
         'Italy, Greece, Turkey', 'marble.jpg', 'CaCO3', 'N/A', 'Polished', 'N/A'),
        
        ('Sandstone', 'Sedimentary', 'Tan/Brown', 6.0,
         'Sandstone is a clastic sedimentary rock composed mainly of sand-sized mineral particles.',
         'Worldwide', 'sandstone.jpg', 'SiO2', 'N/A', 'Dull', 'N/A'),
        
        ('Slate', 'Metamorphic', 'Gray/Black', 5.5,
         'Slate is a fine-grained metamorphic rock that splits into thin layers.',
         'Wales, Spain, Brazil', 'slate.jpg', 'Complex', 'N/A', 'Dull', 'N/A')
    ]
    
    # Insert sample data
    cursor.executemany('''
        INSERT OR REPLACE INTO minerals 
        (name, type, color, hardness, description, location, image_path, 
         chemical_formula, crystal_system, luster, streak)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', sample_minerals)
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get a database connection"""
    conn = sqlite3.connect('minerals.db')
    conn.row_factory = sqlite3.Row
    return conn

def search_minerals(query=None, mineral_type=None, color=None, hardness_min=None, hardness_max=None):
    """Search minerals based on various criteria"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM minerals WHERE 1=1"
    params = []
    
    if query:
        sql += " AND (name LIKE ? OR description LIKE ?)"
        params.extend([f'%{query}%', f'%{query}%'])
    
    if mineral_type:
        sql += " AND type = ?"
        params.append(mineral_type)
    
    if color:
        sql += " AND color LIKE ?"
        params.append(f'%{color}%')
    
    if hardness_min is not None:
        sql += " AND hardness >= ?"
        params.append(hardness_min)
    
    if hardness_max is not None:
        sql += " AND hardness <= ?"
        params.append(hardness_max)
    
    cursor.execute(sql, params)
    minerals = cursor.fetchall()
    conn.close()
    return minerals

def get_mineral_by_id(mineral_id):
    """Get a specific mineral by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM minerals WHERE id = ?', (mineral_id,))
    mineral = cursor.fetchone()
    conn.close()
    return mineral

def get_all_minerals():
    """Get all minerals"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM minerals ORDER BY name')
    minerals = cursor.fetchall()
    conn.close()
    return minerals

def get_quiz_questions():
    """Get questions for the quiz"""
    return [
        {
            'question': 'Which mineral has the highest hardness?',
            'options': ['Quartz', 'Calcite', 'Mica', 'Pyrite'],
            'correct': 0,
            'explanation': 'Quartz has a hardness of 7.0 on the Mohs scale.'
        },
        {
            'question': 'What type of rock is Granite?',
            'options': ['Sedimentary', 'Metamorphic', 'Igneous', 'None of the above'],
            'correct': 2,
            'explanation': 'Granite is an igneous rock formed from cooled magma.'
        },
        {
            'question': 'Which mineral is known as "fool\'s gold"?',
            'options': ['Quartz', 'Pyrite', 'Feldspar', 'Calcite'],
            'correct': 1,
            'explanation': 'Pyrite is often mistaken for gold due to its metallic luster.'
        },
        {
            'question': 'What is the chemical formula for Quartz?',
            'options': ['CaCO3', 'SiO2', 'FeS2', 'KAlSi3O8'],
            'correct': 1,
            'explanation': 'Quartz is composed of silicon dioxide (SiO2).'
        },
        {
            'question': 'Which mineral has perfect cleavage?',
            'options': ['Quartz', 'Mica', 'Pyrite', 'Calcite'],
            'correct': 1,
            'explanation': 'Mica is known for its perfect cleavage and ability to split into thin sheets.'
        }
    ] 