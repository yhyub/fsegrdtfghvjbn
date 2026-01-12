#!/usr/bin/env python3
"""
Memory Optimization Module for SuperMCP

This module provides memory optimization functionalities including:
- Object pooling for frequently created/destroyed objects
- Garbage collection management
- Memory usage monitoring and alerts
- Memory leak detection
- Cache management
"""

import gc
import weakref
import threading
import time
import logging
import psutil
import os
from typing import Dict, List, Any, Optional, Callable

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('MemoryOptimizer')

class ObjectPool:
    """Object pool for managing reusable objects"""
    
    def __init__(self, create_func: Callable, max_size: int = 100):
        self.create_func = create_func
        self.max_size = max_size
        self.pool: List[Any] = []
        self.lock = threading.Lock()
    
    def get(self) -> Any:
        """Get an object from the pool, or create a new one if pool is empty"""
        with self.lock:
            if self.pool:
                return self.pool.pop()
        return self.create_func()
    
    def put(self, obj: Any) -> bool:
        """Return an object to the pool"""
        with self.lock:
            if len(self.pool) < self.max_size:
                self.pool.append(obj)
                return True
        return False
    
    def clear(self):
        """Clear all objects from the pool"""
        with self.lock:
            self.pool.clear()
    
    def size(self) -> int:
        """Get current pool size"""
        with self.lock:
            return len(self.pool)

class MemoryOptimizer:
    """Main memory optimization class"""
    
    def __init__(self, config):
        self.config = config
        self.object_pools: Dict[str, ObjectPool] = {}
        self.gc_thresholds = gc.get_threshold()
        self.memory_monitor_thread = None
        self.memory_monitor_running = False
        self.memory_alerts = []
        
        # Configure garbage collection
        self._configure_gc()
        
        # Start memory monitor if enabled
        if self.config.get('optimizers.memory.monitor.enabled', False):
            self.start_memory_monitor()
    
    def _configure_gc(self):
        """Configure garbage collection based on settings"""
        enabled = self.config.get('optimizers.memory.gc.enabled', True)
        thresholds = self.config.get('optimizers.memory.gc.thresholds')
        debug_level = self.config.get('optimizers.memory.gc.debug_level', 0)
        
        if enabled:
            gc.enable()
            if thresholds:
                gc.set_threshold(*thresholds)
                self.gc_thresholds = thresholds
            gc.set_debug(debug_level)
            logger.info(f'Garbage collection configured with thresholds: {self.gc_thresholds}')
        else:
            gc.disable()
            logger.info('Garbage collection disabled')
    
    def create_object_pool(self, name: str, create_func: Callable, max_size: int = 100) -> ObjectPool:
        """Create and register a new object pool"""
        if name in self.object_pools:
            logger.warning(f'Object pool {name} already exists')
            return self.object_pools[name]
        
        pool = ObjectPool(create_func, max_size)
        self.object_pools[name] = pool
        logger.info(f'Created object pool: {name} (max size: {max_size})')
        return pool
    
    def get_object_pool(self, name: str) -> Optional[ObjectPool]:
        """Get an existing object pool"""
        return self.object_pools.get(name)
    
    def optimize_memory(self, full=False):
        """Run memory optimization"""
        logger.info('Running memory optimization')
        
        # Force garbage collection
        collected = gc.collect()
        logger.debug(f'Garbage collection collected {collected} objects')
        
        # Clear unused object pools if full optimization
        if full:
            for name, pool in list(self.object_pools.items()):
                if pool.size() == 0:
                    del self.object_pools[name]
                    logger.info(f'Cleared unused object pool: {name}')
    
    def get_memory_usage(self) -> Dict[str, int]:
        """Get current memory usage statistics"""
        process = psutil.Process(os.getpid())
        mem_info = process.memory_info()
        
        result = {
            'rss': mem_info.rss,  # Resident Set Size
            'vms': mem_info.vms,  # Virtual Memory Size
        }
        
        # Check if attributes exist (API varies by platform/version)
        if hasattr(mem_info, 'text'):
            result['text'] = mem_info.text
        
        if hasattr(mem_info, 'data'):
            result['data'] = mem_info.data
            
        if hasattr(mem_info, 'shared'):
            result['shared'] = mem_info.shared
        
        return result
    
    def start_memory_monitor(self):
        """Start the memory monitor thread"""
        if self.memory_monitor_running:
            return
        
        self.memory_monitor_running = True
        interval = self.config.get('optimizers.memory.monitor.interval', 30)
        threshold = self.config.get('optimizers.memory.monitor.alert_threshold')
        
        self.memory_monitor_thread = threading.Thread(
            target=self._memory_monitor_loop,
            args=(interval, threshold),
            daemon=True
        )
        self.memory_monitor_thread.start()
        logger.info(f'Memory monitor started with interval: {interval}s')
    
    def stop_memory_monitor(self):
        """Stop the memory monitor thread"""
        self.memory_monitor_running = False
        if self.memory_monitor_thread:
            self.memory_monitor_thread.join(2)
        logger.info('Memory monitor stopped')
    
    def _memory_monitor_loop(self, interval: int, threshold: Optional[int]):
        """Memory monitor background loop"""
        while self.memory_monitor_running:
            try:
                mem_usage = self.get_memory_usage()
                logger.debug(f'Memory usage: {mem_usage}')
                
                # Check if memory usage exceeds threshold
                if threshold and mem_usage['rss'] > threshold:
                    alert = {
                        'timestamp': time.time(),
                        'memory_usage': mem_usage,
                        'threshold': threshold
                    }
                    self.memory_alerts.append(alert)
                    logger.warning(f'Memory usage alert: RSS={mem_usage["rss"]} exceeds threshold={threshold}')
                    
                    # Run automatic optimization when threshold exceeded
                    self.optimize_memory()
                
                time.sleep(interval)
            except Exception as e:
                logger.error(f'Memory monitor error: {e}')
                time.sleep(interval)
    
    def get_memory_alerts(self) -> List[Dict[str, Any]]:
        """Get all memory alerts"""
        return self.memory_alerts
    
    def clear_memory_alerts(self):
        """Clear all memory alerts"""
        self.memory_alerts.clear()
    
    def get_object_pools_info(self) -> Dict[str, Dict[str, Any]]:
        """Get information about all object pools"""
        info = {}
        for name, pool in self.object_pools.items():
            info[name] = {
                'size': pool.size(),
                'max_size': pool.max_size
            }
        return info
    
    def cleanup(self):
        """Clean up resources"""
        self.stop_memory_monitor()
        
        # Clear all object pools
        for pool in self.object_pools.values():
            pool.clear()
        
        # Force garbage collection
        self.optimize_memory(full=True)
        
        logger.info('Memory optimizer cleanup completed')

# Export the optimizer
def get_optimizer(config):
    """Factory function to create a memory optimizer instance"""
    return MemoryOptimizer(config)
