#!/usr/bin/env python3
"""
Storage Optimization Module for SuperMCP

This module provides storage optimization functionalities including:
- Duplicate file detection and removal
- File compression
- Storage usage monitoring
- Temporary file cleanup
- Disk space optimization
"""

import os
import hashlib
import shutil
import gzip
import time
import threading
import logging
import tempfile
from typing import Dict, List, Any, Optional, Set, Tuple
from pathlib import Path

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('StorageOptimizer')

class StorageOptimizer:
    """Main storage optimization class"""
    
    def __init__(self, config):
        self.config = config
        self.storage_monitor_thread = None
        self.storage_monitor_running = False
        self.storage_alerts = []
        self.scanned_files = set()
        self.duplicate_files = {}
        
        # Configure storage optimization settings
        self._configure_storage()
        
        # Start storage monitor if enabled
        if self.config.get('optimizers.storage.monitor.enabled', False):
            self.start_storage_monitor()
    
    def _configure_storage(self):
        """Configure storage optimization based on settings"""
        self.duplicate_detection_enabled = self.config.get('optimizers.storage.duplicate_detection.enabled', True)
        self.compression_enabled = self.config.get('optimizers.storage.compression.enabled', False)
        self.temp_cleanup_enabled = self.config.get('optimizers.storage.temp_cleanup.enabled', True)
        
        # Get cleanup strategy
        cleanup_strategy = self.config.get('optimizers.storage.cleanup_strategy', {})
        self.aggressive_mode = cleanup_strategy.get('aggressive_mode', False)
        self.include_system_dirs = cleanup_strategy.get('include_system_dirs', False)
        
        # Use aggressive settings if enabled
        if self.aggressive_mode:
            self.temp_cleanup_threshold = cleanup_strategy.get('max_age', 12 * 3600)  # 12 hours
            logger.info(f'Using aggressive cleanup mode with threshold: {self.temp_cleanup_threshold}s')
        else:
            self.temp_cleanup_threshold = self.config.get('optimizers.storage.temp_cleanup.threshold', 3600)  # 1 hour
        
        logger.info(f'Storage optimizer configured:')
        logger.info(f'  - Duplicate detection: {self.duplicate_detection_enabled}')
        logger.info(f'  - Compression: {self.compression_enabled}')
        logger.info(f'  - Temp cleanup: {self.temp_cleanup_enabled} (threshold: {self.temp_cleanup_threshold}s)')
        logger.info(f'  - Aggressive mode: {self.aggressive_mode}')
        logger.info(f'  - Include system dirs: {self.include_system_dirs}')
    
    def calculate_file_hash(self, file_path: str, chunk_size: int = 8192) -> str:
        """Calculate SHA256 hash of a file"""
        hash_sha256 = hashlib.sha256()
        try:
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(chunk_size), b""):
                    hash_sha256.update(chunk)
            return hash_sha256.hexdigest()
        except Exception as e:
            logger.error(f'Error calculating hash for {file_path}: {e}')
            return ""
    
    def find_duplicate_files(self, directory: str, recursive: bool = True, min_size: int = 0) -> Dict[str, List[str]]:
        """Find duplicate files in a directory"""
        if not self.duplicate_detection_enabled:
            logger.warning('Duplicate detection is disabled')
            return {}
        
        logger.info(f'Searching for duplicate files in {directory} (recursive: {recursive}, min_size: {min_size})')
        
        file_hashes: Dict[str, List[str]] = {}
        total_files = 0
        processed_files = 0
        
        try:
            # Walk through directory
            for root, _, files in os.walk(directory):
                total_files += len(files)
                
                for file_name in files:
                    file_path = os.path.join(root, file_name)
                    
                    # Skip if file is too small
                    file_size = os.path.getsize(file_path)
                    if file_size < min_size:
                        continue
                    
                    # Calculate hash
                    file_hash = self.calculate_file_hash(file_path)
                    if not file_hash:
                        continue
                    
                    # Add to hash map
                    if file_hash in file_hashes:
                        file_hashes[file_hash].append(file_path)
                    else:
                        file_hashes[file_hash] = [file_path]
                    
                    processed_files += 1
                    if processed_files % 100 == 0:
                        logger.info(f'Processed {processed_files}/{total_files} files')
                
                if not recursive:
                    break
        except Exception as e:
            logger.error(f'Error searching for duplicates: {e}')
            return {}
        
        # Filter to keep only duplicates
        duplicates = {hash_val: paths for hash_val, paths in file_hashes.items() if len(paths) > 1}
        
        self.duplicate_files = duplicates
        logger.info(f'Found {len(duplicates)} duplicate file groups ({sum(len(paths) - 1 for paths in duplicates.values())} duplicates total)')
        
        return duplicates
    
    def remove_duplicates(self, keep_first: bool = True, dry_run: bool = True) -> Dict[str, Dict[str, Any]]:
        """Remove duplicate files, keeping only the first occurrence or according to rules"""
        if not self.duplicate_files:
            logger.warning('No duplicate files found')
            return {}
        
        result = {
            'dry_run': dry_run,
            'total_duplicate_groups': len(self.duplicate_files),
            'total_duplicates': sum(len(paths) - 1 for paths in self.duplicate_files.values()),
            'removed_files': [],
            'saved_space': 0
        }
        
        logger.info(f'Removing duplicates (dry_run: {dry_run}, keep_first: {keep_first})')
        
        for hash_val, file_paths in self.duplicate_files.items():
            if len(file_paths) < 2:
                continue
            
            # Determine which files to keep
            if keep_first:
                files_to_keep = [file_paths[0]]
                files_to_remove = file_paths[1:]
            else:
                # Keep the newest file
                sorted_files = sorted(file_paths, key=os.path.getmtime, reverse=True)
                files_to_keep = [sorted_files[0]]
                files_to_remove = sorted_files[1:]
            
            # Calculate saved space
            if files_to_remove:
                file_size = os.path.getsize(files_to_keep[0])
                saved_space = file_size * len(files_to_remove)
                result['saved_space'] += saved_space
            
            # Remove files
            for file_path in files_to_remove:
                result['removed_files'].append(file_path)
                if not dry_run:
                    try:
                        os.remove(file_path)
                        logger.debug(f'Removed duplicate: {file_path}')
                    except Exception as e:
                        logger.error(f'Error removing {file_path}: {e}')
        
        logger.info(f'Removed {len(result["removed_files"])} duplicate files, saved {result["saved_space"]} bytes')
        return result
    
    def compress_files(self, file_paths: List[str], level: int = 9) -> List[Dict[str, Any]]:
        """Compress files using gzip"""
        if not self.compression_enabled:
            logger.warning('Compression is disabled')
            return []
        
        results = []
        logger.info(f'Compressing {len(file_paths)} files with level {level}')
        
        for file_path in file_paths:
            if not os.path.exists(file_path):
                logger.warning(f'File not found: {file_path}')
                continue
            
            compressed_path = file_path + '.gz'
            try:
                with open(file_path, 'rb') as f_in:
                    with gzip.open(compressed_path, 'wb', compresslevel=level) as f_out:
                        shutil.copyfileobj(f_in, f_out)
                
                original_size = os.path.getsize(file_path)
                compressed_size = os.path.getsize(compressed_path)
                compression_ratio = (1 - compressed_size / original_size) * 100
                
                results.append({
                    'original_path': file_path,
                    'compressed_path': compressed_path,
                    'original_size': original_size,
                    'compressed_size': compressed_size,
                    'compression_ratio': compression_ratio
                })
                
                logger.debug(f'Compressed {file_path} to {compressed_path} ({compression_ratio:.1f}% reduction)')
            except Exception as e:
                logger.error(f'Error compressing {file_path}: {e}')
        
        logger.info(f'Compressed {len(results)} files')
        return results
    
    def cleanup_temporary_files(self, directories: Optional[List[str]] = None, dry_run: bool = True) -> Dict[str, Any]:
        """Clean up temporary files"""
        if not self.temp_cleanup_enabled:
            logger.warning('Temporary file cleanup is disabled')
            return {}
        
        if not directories:
            directories = [tempfile.gettempdir()]
        
        logger.info(f'Cleaning up temporary files in {directories} (dry_run: {dry_run})')
        
        result = {
            'dry_run': dry_run,
            'directories': directories,
            'removed_files': [],
            'removed_dirs': [],
            'saved_space': 0
        }
        
        current_time = time.time()
        
        for directory in directories:
            if not os.path.exists(directory):
                logger.warning(f'Directory not found: {directory}')
                continue
            
            try:
                for root, dirs, files in os.walk(directory):
                    # Clean up files
                    for file_name in files:
                        file_path = os.path.join(root, file_name)
                        try:
                            file_stats = os.stat(file_path)
                            if current_time - file_stats.st_mtime > self.temp_cleanup_threshold:
                                result['removed_files'].append(file_path)
                                result['saved_space'] += file_stats.st_size
                                if not dry_run:
                                    os.remove(file_path)
                        except Exception as e:
                            logger.debug(f'Error checking {file_path}: {e}')
                    
                    # Clean up empty directories
                    for dir_name in dirs:
                        dir_path = os.path.join(root, dir_name)
                        try:
                            if not os.listdir(dir_path):
                                result['removed_dirs'].append(dir_path)
                                if not dry_run:
                                    os.rmdir(dir_path)
                        except Exception as e:
                            logger.debug(f'Error checking {dir_path}: {e}')
            except Exception as e:
                logger.error(f'Error cleaning up {directory}: {e}')
        
        logger.info(f'Cleaned up {len(result["removed_files"])} files and {len(result["removed_dirs"])} directories, saved {result["saved_space"]} bytes')
        return result
    
    def get_storage_usage(self, path: str = '/') -> Dict[str, int]:
        """Get storage usage statistics for a path"""
        try:
            total, used, free = shutil.disk_usage(path)
            return {
                'total': total,
                'used': used,
                'free': free,
                'percentage': (used / total) * 100 if total > 0 else 0
            }
        except Exception as e:
            logger.error(f'Error getting storage usage for {path}: {e}')
            return {}
    
    def start_storage_monitor(self):
        """Start the storage monitor thread"""
        if self.storage_monitor_running:
            return
        
        self.storage_monitor_running = True
        interval = self.config.get('optimizers.storage.monitor.interval', 300)  # 5 minutes
        threshold = self.config.get('optimizers.storage.monitor.alert_threshold')  # Percentage
        
        self.storage_monitor_thread = threading.Thread(
            target=self._storage_monitor_loop,
            args=(interval, threshold),
            daemon=True
        )
        self.storage_monitor_thread.start()
        logger.info(f'Storage monitor started with interval: {interval}s')
    
    def stop_storage_monitor(self):
        """Stop the storage monitor thread"""
        self.storage_monitor_running = False
        if self.storage_monitor_thread:
            self.storage_monitor_thread.join(2)
        logger.info('Storage monitor stopped')
    
    def _storage_monitor_loop(self, interval: int, threshold: Optional[float]):
        """Storage monitor background loop"""
        while self.storage_monitor_running:
            try:
                # Check storage usage
                usage = self.get_storage_usage()
                logger.debug(f'Storage usage: {usage}')
                
                # Check if usage exceeds threshold
                if threshold and usage and usage['percentage'] > threshold:
                    alert = {
                        'timestamp': time.time(),
                        'storage_usage': usage,
                        'threshold': threshold
                    }
                    self.storage_alerts.append(alert)
                    logger.warning(f'Storage usage alert: {usage["percentage"]:.1f}% exceeds threshold={threshold}%')
                    
                    # Run automatic cleanup when threshold exceeded
                    self.optimize_storage()
                
                time.sleep(interval)
            except Exception as e:
                logger.error(f'Storage monitor error: {e}')
                time.sleep(interval)
    
    def optimize_storage(self, dry_run: bool = True) -> Dict[str, Any]:
        """Run comprehensive storage optimization"""
        logger.info(f'Running comprehensive storage optimization (dry_run: {dry_run})')
        
        result = {
            'dry_run': dry_run,
            'duplicate_cleanup': {},
            'temp_cleanup': {},
            'storage_usage_before': self.get_storage_usage()
        }
        
        # Clean up temporary files
        if self.temp_cleanup_enabled:
            result['temp_cleanup'] = self.cleanup_temporary_files(dry_run=dry_run)
        
        # Clean up duplicate files in configured directories
        if self.duplicate_detection_enabled:
            cleanup_dirs = self.config.get('optimizers.storage.duplicate_detection.directories', [])
            for directory in cleanup_dirs:
                if os.path.exists(directory):
                    self.find_duplicate_files(directory, recursive=True)
                    if self.duplicate_files:
                        result['duplicate_cleanup'] = self.remove_duplicates(dry_run=dry_run)
                        break
        
        result['storage_usage_after'] = self.get_storage_usage()
        
        logger.info('Storage optimization completed')
        return result
    
    def get_storage_alerts(self) -> List[Dict[str, Any]]:
        """Get all storage alerts"""
        return self.storage_alerts
    
    def clear_storage_alerts(self):
        """Clear all storage alerts"""
        self.storage_alerts.clear()
    
    def cleanup(self):
        """Clean up resources"""
        self.stop_storage_monitor()
        logger.info('Storage optimizer cleanup completed')

# Export the optimizer
def get_optimizer(config):
    """Factory function to create a storage optimizer instance"""
    return StorageOptimizer(config)
