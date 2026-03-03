
import subprocess
import pickle
import hashlib

def run_command(user_input):
    # VULNERABILITY: shell injection risk
    subprocess.call(user_input, shell=True)

def load_data(user_data):
    # VULNERABILITY: unsafe deserialization
    return pickle.loads(user_data)

def hash_password(password):
    # VULNERABILITY: weak hashing algorithm
    return hashlib.md5(password.encode()).hexdigest()

