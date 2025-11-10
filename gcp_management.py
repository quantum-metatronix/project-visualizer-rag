from flask import Blueprint, request, jsonify
import subprocess
import os
import json

gcp_bp = Blueprint('gcp', __name__, url_prefix='/api/gcp')

@gcp_bp.route('/vm/list', methods=['GET'])
def list_vms():
    """List all GCP VM instances"""
    try:
        result = subprocess.run([
            'gcloud', 'compute', 'instances', 'list', 
            '--format=json'
        ], capture_output=True, text=True, check=True)
        
        instances = json.loads(result.stdout)
        return jsonify({
            'success': True,
            'instances': instances
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            'success': False,
            'error': f'Failed to list VMs: {e.stderr}'
        }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@gcp_bp.route('/vm/create', methods=['POST'])
def create_vm():
    """Create a new GCP VM instance"""
    data = request.get_json()
    
    name = data.get('name')
    zone = data.get('zone', 'us-central1-a')
    machine_type = data.get('machine_type', 'e2-micro')
    image_family = data.get('image_family', 'ubuntu-2004-lts')
    image_project = data.get('image_project', 'ubuntu-os-cloud')
    
    if not name:
        return jsonify({
            'success': False,
            'error': 'VM name is required'
        }), 400
    
    try:
        result = subprocess.run([
            'gcloud', 'compute', 'instances', 'create', name,
            '--zone', zone,
            '--machine-type', machine_type,
            '--image-family', image_family,
            '--image-project', image_project,
            '--boot-disk-size', '10GB',
            '--boot-disk-type', 'pd-standard',
            '--format=json'
        ], capture_output=True, text=True, check=True)
        
        instance_info = json.loads(result.stdout)
        return jsonify({
            'success': True,
            'instance': instance_info
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            'success': False,
            'error': f'Failed to create VM: {e.stderr}'
        }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@gcp_bp.route('/vm/<instance_name>/start', methods=['POST'])
def start_vm(instance_name):
    """Start a GCP VM instance"""
    zone = request.json.get('zone', 'us-central1-a')
    
    try:
        result = subprocess.run([
            'gcloud', 'compute', 'instances', 'start', instance_name,
            '--zone', zone
        ], capture_output=True, text=True, check=True)
        
        return jsonify({
            'success': True,
            'message': f'VM {instance_name} started successfully'
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            'success': False,
            'error': f'Failed to start VM: {e.stderr}'
        }), 500

@gcp_bp.route('/vm/<instance_name>/stop', methods=['POST'])
def stop_vm(instance_name):
    """Stop a GCP VM instance"""
    zone = request.json.get('zone', 'us-central1-a')
    
    try:
        result = subprocess.run([
            'gcloud', 'compute', 'instances', 'stop', instance_name,
            '--zone', zone
        ], capture_output=True, text=True, check=True)
        
        return jsonify({
            'success': True,
            'message': f'VM {instance_name} stopped successfully'
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            'success': False,
            'error': f'Failed to stop VM: {e.stderr}'
        }), 500

@gcp_bp.route('/files/upload', methods=['POST'])
def upload_file():
    """Upload a file to GCP VM"""
    data = request.get_json()
    
    local_path = data.get('local_path')
    remote_path = data.get('remote_path')
    instance_name = data.get('instance_name')
    zone = data.get('zone', 'us-central1-a')
    
    if not all([local_path, remote_path, instance_name]):
        return jsonify({
            'success': False,
            'error': 'local_path, remote_path, and instance_name are required'
        }), 400
    
    try:
        result = subprocess.run([
            'gcloud', 'compute', 'scp', local_path,
            f'{instance_name}:{remote_path}',
            '--zone', zone
        ], capture_output=True, text=True, check=True)
        
        return jsonify({
            'success': True,
            'message': f'File uploaded to {instance_name}:{remote_path}'
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            'success': False,
            'error': f'Failed to upload file: {e.stderr}'
        }), 500

@gcp_bp.route('/files/download', methods=['POST'])
def download_file():
    """Download a file from GCP VM"""
    data = request.get_json()
    
    remote_path = data.get('remote_path')
    local_path = data.get('local_path')
    instance_name = data.get('instance_name')
    zone = data.get('zone', 'us-central1-a')
    
    if not all([remote_path, local_path, instance_name]):
        return jsonify({
            'success': False,
            'error': 'remote_path, local_path, and instance_name are required'
        }), 400
    
    try:
        result = subprocess.run([
            'gcloud', 'compute', 'scp',
            f'{instance_name}:{remote_path}',
            local_path,
            '--zone', zone
        ], capture_output=True, text=True, check=True)
        
        return jsonify({
            'success': True,
            'message': f'File downloaded from {instance_name}:{remote_path}'
        })
    except subprocess.CalledProcessError as e:
        return jsonify({
            'success': False,
            'error': f'Failed to download file: {e.stderr}'
        }), 500

@gcp_bp.route('/ssh/<instance_name>', methods=['POST'])
def ssh_to_vm(instance_name):
    """Get SSH command for connecting to VM"""
    zone = request.json.get('zone', 'us-central1-a')
    
    ssh_command = f'gcloud compute ssh {instance_name} --zone={zone}'
    
    return jsonify({
        'success': True,
        'ssh_command': ssh_command,
        'message': f'Use this command to SSH into {instance_name}'
    })

