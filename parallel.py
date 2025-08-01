# from openai import OpenAI
# import threading

# # Set your OpenAI API key
# API = 'hf-123'
# BASE='http://77.37.126.131:8080/v1/'
# MODEL_NAME='NousResearch/Hermes-3-Llama-3.1-8B'

# client = OpenAI(
#     api_key=API,  # Replace with your actual API key
#     base_url=BASE  # Replace with your custom base URL
# )
# # Function to send an API request and fetch the response
# def fetch_response(prompt, thread_id):
#     try:
#         response = client.chat.completions.create(
#                 model=MODEL_NAME,
#                 temperature=0.9,
#                 max_tokens=1500,
#                 messages=[{
#                     "role": "system", 
#                     "content": "You are a helpful assistant."
#                 }, {
#                     "role": "user", 
#                     "content": prompt
#                 }]
#         )   
#         print(f"Response from Thread {thread_id}:\n{response.choices[0].message.content}\n")
#     except Exception as e:
#         print(f"Error in Thread {thread_id}: {str(e)}")

# # Random unrelated prompts
# prompts = [
#     "Describe the process of making the perfect cup of coffee.",
#     "What are the latest trends in artificial intelligence for 2025?",
#     "How would you go about exploring a newly discovered planet?",
#     "Explain the history of the Eiffel Tower in Paris.",
#     "What are the major challenges in the global shipping industry?"
# ]

# # Function to start threads for parallel API calls
# def run_parallel_requests(prompts):
#     threads = []
    
#     # Start a thread for each prompt
#     for i, prompt in enumerate(prompts):
#         thread = threading.Thread(target=fetch_response, args=(prompt, i+1))
#         threads.append(thread)
#         thread.start()

#     # Wait for all threads to complete
#     for thread in threads:
#         thread.join()

# # Run the parallel requests
# run_parallel_requests(prompts)















import multiprocessing
import os
import psutil
import platform
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def get_cpu_info():
    """Get comprehensive CPU information"""
    
    print("=== CPU Core Information ===")
    
    # Method 1: multiprocessing.cpu_count() - Most common
    logical_cores = multiprocessing.cpu_count()
    print(f"1. multiprocessing.cpu_count(): {logical_cores} (logical cores)")
    
    # Method 2: os.cpu_count() - Alternative method
    os_cpu_count = os.cpu_count()
    print(f"2. os.cpu_count(): {os_cpu_count} (logical cores)")
    
    # Method 3: Using psutil for detailed info
    try:
        physical_cores = psutil.cpu_count(logical=False)
        logical_cores_psutil = psutil.cpu_count(logical=True)
        print(f"3. psutil.cpu_count(logical=False): {physical_cores} (physical cores)")
        print(f"4. psutil.cpu_count(logical=True): {logical_cores_psutil} (logical cores)")
        
        # CPU frequency info
        cpu_freq = psutil.cpu_freq()
        if cpu_freq:
            print(f"5. CPU Frequency: {cpu_freq.current:.2f} MHz (max: {cpu_freq.max:.2f} MHz)")
        
        # CPU usage per core
        cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
        print(f"6. CPU Usage per core: {[f'{usage:.1f}%' for usage in cpu_percent]}")
        
    except ImportError:
        print("3-6. psutil not available (install with: pip install psutil)")
    
    # Method 4: Platform-specific information
    print(f"7. Platform: {platform.system()} {platform.release()}")
    print(f"8. Machine: {platform.machine()}")
    print(f"9. Processor: {platform.processor()}")
    
    return {
        'logical_cores': logical_cores,
        'physical_cores': physical_cores if 'physical_cores' in locals() else None,
        'platform': platform.system()
    }

def recommend_thread_count(task_type="io_bound"):
    """Recommend optimal thread count based on task type and CPU info"""
    
    cpu_info = get_cpu_info()
    logical_cores = cpu_info['logical_cores']
    physical_cores = cpu_info.get('physical_cores', logical_cores)
    
    print(f"\n=== Thread Count Recommendations ===")
    
    if task_type == "io_bound":
        # For I/O bound tasks (like API calls), you can use more threads
        recommended = logical_cores * 2  # or even 4x for heavy I/O
        conservative = logical_cores
        aggressive = logical_cores * 4
        
        print(f"I/O Bound Tasks (API calls, file operations):")
        print(f"  - Conservative: {conservative} threads")
        print(f"  - Recommended: {recommended} threads")
        print(f"  - Aggressive: {aggressive} threads")
        
    elif task_type == "cpu_bound":
        # For CPU bound tasks, use physical cores
        recommended = physical_cores or logical_cores
        
        print(f"CPU Bound Tasks (calculations, processing):")
        print(f"  - Recommended: {recommended} threads (use ProcessPoolExecutor instead)")
        print(f"  - Note: For CPU-intensive tasks, consider multiprocessing over threading")
        
    elif task_type == "mixed":
        # Mixed workload
        recommended = logical_cores
        
        print(f"Mixed Tasks:")
        print(f"  - Recommended: {recommended} threads")
    
    return recommended

def test_optimal_thread_count(text_items_count=1000, batch_size=200):
    """Test different thread counts to find optimal performance"""
    
    logical_cores = multiprocessing.cpu_count()
    
    # Test different thread counts
    thread_counts = [
        1,                          # Single threaded
        logical_cores // 2,         # Half cores
        logical_cores,              # Equal to cores
        logical_cores * 2,          # 2x cores
        logical_cores * 4,          # 4x cores (aggressive for I/O)
    ]
    
    # Remove duplicates and invalid values
    thread_counts = list(set([t for t in thread_counts if t > 0]))
    thread_counts.sort()
    
    print(f"\n=== Performance Testing Recommendations ===")
    print(f"For {text_items_count} items with batch size {batch_size}:")
    print(f"Number of batches: {(text_items_count + batch_size - 1) // batch_size}")
    
    for thread_count in thread_counts:
        efficiency = min(100, (thread_count / logical_cores) * 100)
        print(f"  - {thread_count:2d} threads: {'Good' if thread_count <= logical_cores * 2 else 'May cause overhead'}")

def dynamic_thread_count():
    """Dynamically determine thread count based on system load"""
    
    try:
        # Get current CPU usage
        cpu_usage = psutil.cpu_percent(interval=1)
        logical_cores = multiprocessing.cpu_count()
        
        # Adjust thread count based on current load
        if cpu_usage < 50:
            # System is idle, can use more threads
            recommended = logical_cores * 2
            reason = "System idle - using 2x cores"
        elif cpu_usage < 80:
            # Moderate load, use standard threading
            recommended = logical_cores
            reason = "Moderate load - using 1x cores"
        else:
            # High load, be conservative
            recommended = max(1, logical_cores // 2)
            reason = "High load - using 0.5x cores"
        
        print(f"\n=== Dynamic Thread Count ===")
        print(f"Current CPU usage: {cpu_usage:.1f}%")
        print(f"Recommended threads: {recommended} ({reason})")
        
        return recommended
        
    except ImportError:
        # Fallback if psutil not available
        return multiprocessing.cpu_count()

# Usage examples for your translation code
class OptimalTranslationConfig:
    """Configuration class with automatic CPU optimization"""
    
    def __init__(self, task_type="io_bound"):
        self.logical_cores = multiprocessing.cpu_count()
        
        # Get physical cores if available
        try:
            self.physical_cores = psutil.cpu_count(logical=False)
        except ImportError:
            self.physical_cores = self.logical_cores
        
        # Set optimal thread count based on task type
        if task_type == "io_bound":
            # Translation API calls are I/O bound
            self.num_threads = min(32, self.logical_cores * 2)  # Cap at 32 to avoid API limits
        elif task_type == "cpu_bound":
            self.num_threads = self.physical_cores
        else:
            self.num_threads = self.logical_cores
        
        # Adjust batch size based on thread count
        self.batch_size = max(50, 200 * self.logical_cores // 8)  # Scale batch size with cores
        
        print(f"Auto-configured for {self.logical_cores} logical cores:")
        print(f"  - Threads: {self.num_threads}")
        print(f"  - Batch size: {self.batch_size}")
    
    def get_config(self):
        return {
            'num_threads': self.num_threads,
            'batch_size': self.batch_size,
            'logical_cores': self.logical_cores,
            'physical_cores': self.physical_cores
        }

def main():
    """Main function to run all CPU analysis"""
    
    # Get basic CPU info
    cpu_info = get_cpu_info()
    
    # Get recommendations for different task types
    recommend_thread_count("io_bound")  # For your translation API calls
    recommend_thread_count("cpu_bound")
    
    # Test optimal thread counts
    test_optimal_thread_count()
    
    # Dynamic thread count based on current load
    dynamic_thread_count()
    
    # Show optimal config for translation
    print(f"\n=== Optimal Config for Translation ===")
    config = OptimalTranslationConfig("io_bound")
    
    return config.get_config()

if __name__ == "__main__":
    config = main()
    
    # Example of how to use in your translation code:
    print(f"\n=== Usage in Translation Code ===")
    print(f"""
# In your translation function:
optimal_config = OptimalTranslationConfig("io_bound")

translated_items = translate_text_items(
    text_items=text_items,
    client=client,
    model_name="SelfHosted",
    batch_size={config['batch_size']},
    num_threads={config['num_threads']},
    debug=False
)
""")