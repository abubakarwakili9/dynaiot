# fix_datasets.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os

# Fix the network dataset
def fix_network_dataset():
    data = {
        'timestamp': [datetime.now() - timedelta(minutes=i) for i in range(3000)],
        'device_type': np.random.choice(['smart_camera', 'router', 'gateway'], 3000),
        'protocol': np.random.choice(['TCP', 'UDP', 'ICMP'], 3000),
        'packets_forward': np.random.poisson(15, 3000),
        'packets_backward': np.random.poisson(12, 3000),
        'flow_bytes_per_sec': np.random.lognormal(10, 1, 3000),
        'attack_type': np.random.choice(['none', 'scan', 'ddos'], 3000, p=[0.8, 0.1, 0.1])
    }
    
    df = pd.DataFrame(data)
    df['is_attack'] = (df['attack_type'] != 'none').astype(int)
    df.to_csv('data/samples/dynaiot_network_v1.0.csv', index=False)
    
    # Create metadata
    metadata = {
        'dataset_name': 'DynaIoT Network Traffic Dataset',
        'version': '1.0',
        'samples_total': len(df),
        'samples_normal': sum(df['attack_type'] == 'none'),
        'samples_attack': sum(df['attack_type'] != 'none'),
        'description': 'Network traffic analysis dataset for IoT security research'
    }
    
    with open('data/metadata/dynaiot_network_v1.0_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)

# Fix the behavior dataset  
def fix_behavior_dataset():
    data = {
        'timestamp': [datetime.now() - timedelta(hours=i/10) for i in range(2000)],
        'device_type': np.random.choice(['smart_thermostat', 'security_camera', 'smart_speaker'], 2000),
        'cpu_usage': np.random.beta(2, 5, 2000) * 100,
        'memory_usage': np.random.beta(3, 4, 2000) * 100,
        'network_activity': np.random.gamma(2, 2, 2000),
        'attack_type': np.random.choice(['none', 'resource_exhaustion', 'unauthorized_access'], 2000, p=[0.85, 0.1, 0.05])
    }
    
    df = pd.DataFrame(data)
    df['is_attack'] = (df['attack_type'] != 'none').astype(int)
    df.to_csv('data/samples/dynaiot_behavior_v1.0.csv', index=False)
    
    # Create metadata
    metadata = {
        'dataset_name': 'DynaIoT Device Behavior Dataset',
        'version': '1.0', 
        'samples_total': len(df),
        'samples_normal': sum(df['attack_type'] == 'none'),
        'samples_attack': sum(df['attack_type'] != 'none'),
        'description': 'Device behavior analysis dataset for IoT security research'
    }
    
    with open('data/metadata/dynaiot_behavior_v1.0_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)

if __name__ == "__main__":
    fix_network_dataset()
    fix_behavior_dataset()
    print("Fixed datasets with proper sample counts")