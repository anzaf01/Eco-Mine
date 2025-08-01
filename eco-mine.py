from flask import Flask, request, render_template, redirect, url_for, jsonify, session, flash
from functools import wraps
import json
import time
import random
from hashlib import sha256
from uuid import uuid4
from collections import defaultdict
from datetime import datetime, timedelta
import re

app = Flask(__name__)
app.secret_key = 'ecomine_secret_key_2025'

# ------------------------
# User Management System
# ------------------------
class UserManager:
    def __init__(self):
        self.users = {
            'admin': {
                'password': 'admin123',
                'email': 'admin@ecomine.com',
                'role': 'admin',
                'created_at': datetime.now()
            },
            'eco_miner_1': {
                'password': 'miner123',
                'email': 'miner1@ecomine.com',
                'role': 'miner',
                'created_at': datetime.now()
            },
            'eco_miner_2': {
                'password': 'miner123',
                'email': 'miner2@ecomine.com',
                'role': 'miner',
                'created_at': datetime.now()
            },
            'eco_miner_3': {
                'password': 'miner123',
                'email': 'miner3@ecomine.com',
                'role': 'miner',
                'created_at': datetime.now()
            }
        }
    
    def authenticate(self, username, password):
        if username in self.users and self.users[username]['password'] == password:
            return True
        return False
    
    def get_user(self, username):
        return self.users.get(username)
    
    def create_user(self, username, password, email):
        if username in self.users:
            return False
        self.users[username] = {
            'password': password,
            'email': email,
            'role': 'miner',
            'created_at': datetime.now()
        }
        return True

# ------------------------
# Chatbot System
# ------------------------
class EcoMineChatbot:
    def __init__(self):
        self.responses = {
            'greeting': [
                "Hello! I'm EcoMine Assistant. How can I help you with sustainable blockchain mining?",
                "Hi there! Welcome to EcoMine. I'm here to help you with eco-friendly mining!",
                "Greetings! I'm your EcoMine guide. What would you like to know about sustainable blockchain?"
            ],
            'mining': [
                "Mining in EcoMine is eco-friendly! Higher eco scores give you better rewards. Try performing eco actions to boost your score!",
                "To mine blocks, enter your miner address and click 'Mine Block'. Your eco score affects your mining rewards!",
                "Mining rewards are calculated based on your eco score. The greener you are, the more you earn!"
            ],
            'eco_score': [
                "Your eco score represents your environmental impact. Higher scores mean better mining rewards!",
                "Boost your eco score by performing eco actions or buying sustainable items from the shop!",
                "Eco score is calculated from your sustainable actions. Plant trees, switch to clean energy, and recycle!"
            ],
            'shop': [
                "Visit the Marketplace to buy sustainable mining equipment and eco-friendly products!",
                "The shop has solar panels, bamboo mining rigs, and other green technologies!",
                "Every purchase in the shop contributes to your eco score and helps the environment!"
            ],
            'leaderboard': [
                "Check the Leaderboard to see top sustainable miners! Rankings are based on eco scores and balances.",
                "The leaderboard shows who's leading in environmental excellence!",
                "Compete with other miners for the highest eco score and sustainable practices!"
            ],
            'help': [
                "I can help you with mining, eco scores, shop items, leaderboard, and general EcoMine questions!",
                "Ask me about sustainable mining, eco actions, shop purchases, or blockchain exploration!",
                "I'm here to guide you through EcoMine's sustainable blockchain platform!"
            ],
            'unknown': [
                "I'm not sure about that. Try asking about mining, eco scores, shop, or leaderboard!",
                "That's beyond my knowledge. I can help with EcoMine features and sustainable mining!",
                "I don't understand that. Ask me about EcoMine's features and eco-friendly mining!"
            ]
        }
    
    def get_response(self, message):
        message = message.lower().strip()
        
        # Greeting patterns
        if any(word in message for word in ['hello', 'hi', 'hey', 'greetings']):
            return random.choice(self.responses['greeting'])
        
        # Mining patterns
        if any(word in message for word in ['mine', 'mining', 'block', 'reward']):
            return random.choice(self.responses['mining'])
        
        # Eco score patterns
        if any(word in message for word in ['eco', 'score', 'environment', 'green', 'sustainable']):
            return random.choice(self.responses['eco_score'])
        
        # Shop patterns
        if any(word in message for word in ['shop', 'buy', 'purchase', 'market', 'item']):
            return random.choice(self.responses['shop'])
        
        # Leaderboard patterns
        if any(word in message for word in ['leaderboard', 'rank', 'top', 'competition']):
            return random.choice(self.responses['leaderboard'])
        
        # Help patterns
        if any(word in message for word in ['help', 'what', 'how', 'guide', 'assist']):
            return random.choice(self.responses['help'])
        
        return random.choice(self.responses['unknown'])

# ------------------------
# EcoMine Blockchain Components
# ------------------------
class Block:
    def __init__(self, index, timestamp, transactions, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = json.dumps(self.__dict__, sort_keys=True)
        return sha256(block_string.encode()).hexdigest()

class EcoMineBlockchain:
    def __init__(self):
        self.chain = []
        self.current_transactions = []
        self.difficulty = 3
        self.balances = defaultdict(float)
        self.user_stats = defaultdict(dict)
        self.leaderboard = []
        self.eco_actions = []
        self.shop_items = []
        self.create_genesis_block()
        self.initialize_game_data()

    def create_genesis_block(self):
        genesis_block = Block(0, time.time(), [], "0")
        self.chain.append(genesis_block)

    def initialize_game_data(self):
        # Initialize user balances
        self.balances['eco_miner_1'] = 100
        self.balances['eco_miner_2'] = 75
        self.balances['eco_miner_3'] = 50
        
        # Initialize user stats
        self.user_stats['eco_miner_1'] = {
            'level': 5,
            'experience': 1250,
            'eco_score': 85,
            'blocks_mined': 12,
            'total_earned': 150,
            'achievements': ['First Block', 'Eco Warrior', 'Green Miner']
        }
        self.user_stats['eco_miner_2'] = {
            'level': 3,
            'experience': 750,
            'eco_score': 72,
            'blocks_mined': 8,
            'total_earned': 95,
            'achievements': ['First Block', 'Eco Warrior']
        }
        self.user_stats['eco_miner_3'] = {
            'level': 2,
            'experience': 400,
            'eco_score': 58,
            'blocks_mined': 5,
            'total_earned': 60,
            'achievements': ['First Block']
        }

        # Initialize shop items
        self.shop_items = [
            {'id': 1, 'name': 'Solar Panel Kit', 'price': 50, 'eco_impact': 10, 'description': 'Generate clean energy while mining'},
            {'id': 2, 'name': 'Bamboo Mining Rig', 'price': 75, 'eco_impact': 15, 'description': 'Sustainable mining equipment'},
            {'id': 3, 'name': 'Recycled Hardware', 'price': 30, 'eco_impact': 8, 'description': 'Eco-friendly mining components'},
            {'id': 4, 'name': 'Green Energy Credits', 'price': 25, 'eco_impact': 12, 'description': 'Offset your mining carbon footprint'},
            {'id': 5, 'name': 'Eco Certification', 'price': 100, 'eco_impact': 25, 'description': 'Certified green mining operation'}
        ]

        # Initialize eco actions
        self.eco_actions = [
            {'id': 1, 'name': 'Plant a Tree', 'cost': 10, 'eco_reward': 5, 'description': 'Plant a tree to offset mining impact'},
            {'id': 2, 'name': 'Clean Energy Switch', 'cost': 20, 'eco_reward': 8, 'description': 'Switch to renewable energy sources'},
            {'id': 3, 'name': 'E-Waste Recycling', 'cost': 15, 'eco_reward': 6, 'description': 'Recycle old mining equipment'},
            {'id': 4, 'name': 'Carbon Offset', 'cost': 25, 'eco_reward': 10, 'description': 'Purchase carbon offset credits'},
            {'id': 5, 'name': 'Community Garden', 'cost': 40, 'eco_reward': 15, 'description': 'Start a community garden project'}
        ]

    def get_last_block(self):
        return self.chain[-1]

    def add_transaction(self, sender, recipient, amount, transaction_type="transfer"):
        amount = float(amount)
        if sender != "MINER" and self.balances[sender] < amount:
            return False
        
        transaction = {
            'sender': sender,
            'recipient': recipient,
            'amount': amount,
            'timestamp': time.time(),
            'type': transaction_type
        }
        
        self.current_transactions.append(transaction)
        
        if sender != "MINER":
            self.balances[sender] -= amount
        self.balances[recipient] += amount
        
        # Update user stats for mining rewards
        if transaction_type == "mining_reward":
            if recipient not in self.user_stats:
                self.user_stats[recipient] = {
                    'level': 1,
                    'experience': 0,
                    'eco_score': 0,
                    'blocks_mined': 0,
                    'total_earned': 0,
                    'achievements': []
                }
            
            self.user_stats[recipient]['blocks_mined'] += 1
            self.user_stats[recipient]['total_earned'] += amount
            self.user_stats[recipient]['experience'] += 50
            
            # Level up logic
            new_level = (self.user_stats[recipient]['experience'] // 200) + 1
            if new_level > self.user_stats[recipient]['level']:
                self.user_stats[recipient]['level'] = new_level
                self.user_stats[recipient]['eco_score'] += 5
                
                # Check for achievements
                if self.user_stats[recipient]['blocks_mined'] == 1:
                    self.user_stats[recipient]['achievements'].append('First Block')
                if self.user_stats[recipient]['blocks_mined'] == 5:
                    self.user_stats[recipient]['achievements'].append('Eco Warrior')
                if self.user_stats[recipient]['blocks_mined'] == 10:
                    self.user_stats[recipient]['achievements'].append('Green Miner')
        
        return True

    def proof_of_work(self, block):
        block.nonce = 0
        block.hash = block.compute_hash()
        while not block.hash.startswith('0' * self.difficulty):
            block.nonce += 1
            block.hash = block.compute_hash()
        return block.hash

    def mine_block(self, miner):
        if not self.current_transactions:
            return None
        
        # Calculate mining reward based on eco score
        base_reward = 10.0
        eco_bonus = self.user_stats.get(miner, {}).get('eco_score', 0) * 0.1
        total_reward = base_reward + eco_bonus
        
        self.add_transaction("MINER", miner, total_reward, "mining_reward")
        
        last_block = self.get_last_block()
        new_block = Block(index=last_block.index + 1,
                          timestamp=time.time(),
                          transactions=self.current_transactions[:],
                          previous_hash=last_block.hash)
        new_block.hash = self.proof_of_work(new_block)
        self.chain.append(new_block)
        self.current_transactions = []
        
        # Update leaderboard
        self.update_leaderboard()
        
        return new_block

    def update_leaderboard(self):
        self.leaderboard = []
        for user, stats in self.user_stats.items():
            if user in self.balances:
                self.leaderboard.append({
                    'user': user,
                    'balance': self.balances[user],
                    'level': stats.get('level', 1),
                    'eco_score': stats.get('eco_score', 0),
                    'blocks_mined': stats.get('blocks_mined', 0),
                    'total_earned': stats.get('total_earned', 0)
                })
        
        # Sort by eco score, then by balance
        self.leaderboard.sort(key=lambda x: (x['eco_score'], x['balance']), reverse=True)

    def perform_eco_action(self, user, action_id):
        action = next((a for a in self.eco_actions if a['id'] == action_id), None)
        if not action:
            return False
        
        if self.balances[user] < action['cost']:
            return False
        
        # Deduct cost and add eco reward
        self.balances[user] -= action['cost']
        if user not in self.user_stats:
            self.user_stats[user] = {
                'level': 1,
                'experience': 0,
                'eco_score': 0,
                'blocks_mined': 0,
                'total_earned': 0,
                'achievements': []
            }
        
        self.user_stats[user]['eco_score'] += action['eco_reward']
        self.user_stats[user]['experience'] += 25
        
        # Add transaction record
        self.add_transaction(user, "ECO_SYSTEM", action['cost'], "eco_action")
        
        return True

    def purchase_shop_item(self, user, item_id):
        item = next((i for i in self.shop_items if i['id'] == item_id), None)
        if not item:
            return False
        
        if self.balances[user] < item['price']:
            return False
        
        # Deduct price and add eco impact
        self.balances[user] -= item['price']
        if user not in self.user_stats:
            self.user_stats[user] = {
                'level': 1,
                'experience': 0,
                'eco_score': 0,
                'blocks_mined': 0,
                'total_earned': 0,
                'achievements': []
            }
        
        self.user_stats[user]['eco_score'] += item['eco_impact']
        self.user_stats[user]['experience'] += 15
        
        # Add transaction record
        self.add_transaction(user, "SHOP", item['price'], "shop_purchase")
        
        return True

    def to_dict(self):
        return [block.__dict__ for block in self.chain]

    def get_transaction_history(self):
        history = []
        for block in self.chain:
            for txn in block.transactions:
                txn_copy = txn.copy()
                txn_copy['block'] = block.index
                history.append(txn_copy)
        return history

# ------------------------
# App Initialization
# ------------------------
blockchain = EcoMineBlockchain()
user_manager = UserManager()
chatbot = EcoMineChatbot()
node_id = str(uuid4()).replace('-', '')

# ------------------------
# Flask Routes
# ------------------------
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
@login_required
def index():
    return render_template('index.html', balances=blockchain.balances, username=session.get('username'))

@app.route('/game')
@login_required
def game():
    return render_template('game.html')

@app.route('/leaderboard')
@login_required
def leaderboard():
    return render_template('leaderboard.html')

@app.route('/shop')
@login_required
def shop():
    return render_template('shop.html')

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if user_manager.authenticate(username, password):
            session['username'] = username
            flash('Logged in successfully!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Login failed. Check username and password.', 'danger')
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        
        if user_manager.create_user(username, password, email):
            flash('Your account has been created! You are now able to log in', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username already exists. Please choose a different one.', 'danger')
            return redirect(url_for('register'))
    return render_template('register.html')

@app.route('/chat', methods=['POST'])
def chat():
    message = request.form['message']
    response = chatbot.get_response(message)
    return jsonify({'response': response})

@app.route('/send', methods=['POST'])
def send():
    sender = request.form['sender']
    recipient = request.form['recipient']
    amount = request.form['amount']
    success = blockchain.add_transaction(sender, recipient, amount)
    if not success:
        return "Insufficient funds!", 400
    return redirect(url_for('index'))

@app.route('/mine', methods=['POST'])
def mine():
    miner = request.form['miner']
    new_block = blockchain.mine_block(miner)
    if not new_block:
        return "Nothing to mine!"
    return redirect(url_for('game'))

@app.route('/api/mine', methods=['POST'])
def api_mine():
    data = request.get_json()
    if 'miner' not in data:
        return jsonify({"error": "Miner address required"}), 400
    block = blockchain.mine_block(data['miner'])
    if not block:
        return jsonify({"error": "No transactions to mine"}), 400
    return jsonify(block.__dict__), 201

@app.route('/api/eco_action', methods=['POST'])
def api_eco_action():
    data = request.get_json()
    if not all(k in data for k in ('user', 'action_id')):
        return jsonify({"error": "Missing fields"}), 400
    
    success = blockchain.perform_eco_action(data['user'], data['action_id'])
    if not success:
        return jsonify({"error": "Insufficient balance or invalid action"}), 400
    
    return jsonify({"message": "Eco action performed successfully"}), 201

@app.route('/api/shop_purchase', methods=['POST'])
def api_shop_purchase():
    data = request.get_json()
    if not all(k in data for k in ('user', 'item_id')):
        return jsonify({"error": "Missing fields"}), 400
    
    success = blockchain.purchase_shop_item(data['user'], data['item_id'])
    if not success:
        return jsonify({"error": "Insufficient balance or invalid item"}), 400
    
    return jsonify({"message": "Item purchased successfully"}), 201

@app.route('/api/leaderboard')
def api_leaderboard():
    return jsonify(blockchain.leaderboard)

@app.route('/api/user_stats/<user>')
def api_user_stats(user):
    stats = blockchain.user_stats.get(user, {})
    balance = blockchain.balances.get(user, 0)
    return jsonify({
        'user': user,
        'balance': balance,
        'stats': stats
    })

@app.route('/api/shop_items')
def api_shop_items():
    return jsonify(blockchain.shop_items)

@app.route('/api/eco_actions')
def api_eco_actions():
    return jsonify(blockchain.eco_actions)

@app.route('/chain')
def get_chain():
    return jsonify(blockchain.to_dict())

@app.route('/balances')
def get_balances():
    return jsonify(blockchain.balances)

@app.route('/transactions')
def get_transactions():
    return jsonify(blockchain.get_transaction_history())

if __name__ == '__main__':
    app.run(debug=True)