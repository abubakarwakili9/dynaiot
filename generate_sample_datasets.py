# generate_sample_datasets.py - Create sample IoT security datasets
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os
import random

def generate_comprehensive_iot_dataset(num_samples=5000, filename="dynaiot_comprehensive_v1.0.csv"):
    """Generate comprehensive IoT security dataset covering multiple device types"""
    
    # IoT device types (expanded beyond smart home)
    device_types = [
        'smart_camera', 'smart_thermostat', 'smart_lock', 'smart_hub',
        'industrial_sensor', 'medical_device', 'smart_vehicle', 'smart_meter',
        'router', 'smart_tv', 'voice_assistant', 'security_system'
    ]
    
    # Network protocols
    protocols = ['TCP', 'UDP', 'HTTP', 'HTTPS', 'MQTT', 'CoAP', 'Zigbee', 'LoRa']
    
    # Attack types with realistic distribution
    attack_types = ['none', 'ddos', 'malware', 'botnet', 'mitm', 'injection', 'brute_force', 'replay']
    attack_weights = [0.75, 0.05, 0.04, 0.03, 0.03, 0.03, 0.04, 0.03]  # 75% normal traffic
    
    # Generate base timestamps
    start_time = datetime.now() - timedelta(days=30)
    timestamps = [start_time + timedelta(seconds=i*10) for i in range(num_samples)]
    
    data = {
        'timestamp': timestamps,
        'device_type': np.random.choice(device_types, num_samples),
        'src_ip': [f"192.168.{random.randint(1,10)}.{random.randint(100,254)}" for _ in range(num_samples)],
        'dst_ip': [f"10.0.0.{random.randint(1,254)}" for _ in range(num_samples)],
        'protocol': np.random.choice(protocols, num_samples),
        'src_port': np.random.randint(1024, 65535, num_samples),
        'dst_port': np.random.choice([80, 443, 1883, 5683, 8080], num_samples),
        'packet_size': np.random.normal(1200, 400, num_samples).astype(int),
        'flow_duration': np.random.exponential(5.0, num_samples),
        'bytes_sent': np.random.lognormal(8, 1.5, num_samples).astype(int),
        'bytes_received': np.random.lognormal(7, 1.2, num_samples).astype(int),
        'attack_type': np.random.choice(attack_types, num_samples, p=attack_weights)
    }
    
    # Create realistic correlations
    df = pd.DataFrame(data)
    
    # Adjust packet sizes based on attack type
    df.loc[df['attack_type'] == 'ddos', 'packet_size'] = np.random.normal(64, 10, sum(df['attack_type'] == 'ddos')).astype(int)
    df.loc[df['attack_type'] == 'malware', 'bytes_sent'] *= 5
    
    # Ensure positive values
    df['packet_size'] = df['packet_size'].clip(lower=64)
    df['flow_duration'] = df['flow_duration'].clip(lower=0.1)
    df['bytes_sent'] = df['bytes_sent'].clip(lower=0)
    df['bytes_received'] = df['bytes_received'].clip(lower=0)
    
    # Add label column (binary for ML)
    df['is_attack'] = (df['attack_type'] != 'none').astype(int)
    
    # Save dataset
    filepath = os.path.join('data', 'samples', filename)
    df.to_csv(filepath, index=False)
    
    # Generate metadata
    metadata = {
        'dataset_name': 'DynaIoT Comprehensive Dataset',
        'version': '1.0',
        'samples_total': len(df),
        'samples_normal': sum(df['attack_type'] == 'none'),
        'samples_attack': sum(df['attack_type'] != 'none'),
        'device_types': list(df['device_type'].unique()),
        'protocols': list(df['protocol'].unique()),
        'attack_types': list(df[df['attack_type'] != 'none']['attack_type'].unique()),
        'features': list(df.columns),
        'file_size_mb': round(os.path.getsize(filepath) / (1024*1024), 2),
        'generated_date': datetime.now().isoformat(),
        'description': 'Comprehensive IoT security dataset covering multiple device types and attack scenarios'
    }
    
    metadata_path = os.path.join('data', 'metadata', filename.replace('.csv', '_metadata.json'))
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)
    
    return df, metadata

def generate_network_traffic_dataset(num_samples=3000, filename="dynaiot_network_v1.0.csv"):
    """Generate network-focused IoT security dataset"""
    
    # Network-specific features
    device_types = ['smart_camera', 'industrial_plc', 'smart_meter', 'router', 'gateway']
    protocols = ['TCP', 'UDP', 'ICMP']
    
    data = {
        'timestamp': [datetime.now() - timedelta(minutes=i) for i in range(num_samples)],
        'device_type': np.random.choice(device_types, num_samples),
        'protocol': np.random.choice(protocols, num_samples),
        'flow_id': [f"flow_{i:06d}" for i in range(num_samples)],
        'packets_forward': np.random.poisson(15, num_samples),
        'packets_backward': np.random.poisson(12, num_samples),
        'min_packet_length': np.random.randint(20, 100, num_samples),
        'max_packet_length': np.random.randint(1000, 1500, num_samples),
        'packet_length_mean': np.random.normal(800, 200, num_samples),
        'packet_length_std': np.random.normal(150, 50, num_samples),
        'flow_bytes_per_sec': np.random.lognormal(10, 1, num_samples),
        'flow_packets_per_sec': np.random.lognormal(3, 0.5, num_samples),
        'attack_type': np.random.choice(['none', 'scan', 'ddos', 'infiltration'], 
                                       num_samples, p=[0.8, 0.08, 0.07, 0.05])
    }
    
    df = pd.DataFrame(data)
    df['is_attack'] = (df['attack_type'] != 'none').astype(int)
    
    # Save dataset
    filepath = os.path.join('data', 'samples', filename)
    df.to_csv(filepath, index=False)
    
    return df

def generate_device_behavior_dataset(num_samples=2000, filename="dynaiot_behavior_v1.0.csv"):
    """Generate device behavior analysis dataset"""
    
    device_types = ['smart_thermostat', 'security_camera', 'smart_speaker', 'smart_bulb']
    
    data = {
        'timestamp': [datetime.now() - timedelta(hours=i/10) for i in range(num_samples)],
        'device_id': [f"device_{random.randint(1000,9999)}" for _ in range(num_samples)],
        'device_type': np.random.choice(device_types, num_samples),
        'cpu_usage': np.random.beta(2, 5, num_samples) * 100,
        'memory_usage': np.random.beta(3, 4, num_samples) * 100,
        'network_activity': np.random.gamma(2, 2, num_samples),
        'power_consumption': np.random.normal(15, 5, num_samples),
        'temperature': np.random.normal(45, 10, num_samples),
        'uptime_hours': np.random.exponential(24, num_samples),
        'failed_connections': np.random.poisson(0.5, num_samples),
        'suspicious_processes': np.random.poisson(0.1, num_samples),
        'attack_type': np.random.choice(['none', 'resource_exhaustion', 'unauthorized_access'], 
                                       num_samples, p=[0.85, 0.1, 0.05])
    }
    
    df = pd.DataFrame(data)
    df['is_attack'] = (df['attack_type'] != 'none').astype(int)
    
    # Save dataset
    filepath = os.path.join('data', 'samples', filename)
    df.to_csv(filepath, index=False)
    
    return df

def main():
    """Generate all sample datasets"""
    print("Generating DynaIoT sample datasets...")
    
    # Create directories
    os.makedirs('data/samples', exist_ok=True)
    os.makedirs('data/metadata', exist_ok=True)
    
    # Generate datasets
    print("1. Generating comprehensive dataset...")
    df1, meta1 = generate_comprehensive_iot_dataset()
    print(f"   Created: {meta1['file_size_mb']}MB, {meta1['samples_total']} samples")
    
    print("2. Generating network traffic dataset...")
    df2 = generate_network_traffic_dataset()
    print(f"   Created: Network dataset with {len(df2)} samples")
    
    print("3. Generating device behavior dataset...")
    df3 = generate_device_behavior_dataset()
    print(f"   Created: Behavior dataset with {len(df3)} samples")
    
    print("\nDatasets generated successfully!")
    print("Files created in data/samples/:")
    for file in os.listdir('data/samples'):
        size = os.path.getsize(os.path.join('data/samples', file)) / (1024*1024)
        print(f"  - {file} ({size:.1f} MB)")

if __name__ == "__main__":
    main()