"""
Multiprocessing is a Python module that provides a simple way to run multiple processes in parallel.
It allows you to take advantage of multiple cores or processors on your system and can significantly improve
the performance of your code.
"""

# import multiprocessing
import requests
import concurrent.futures


def download(url, name):
    print(f"Started Downloading {name}")
    response = requests.get(url)
    open(f"IMG/img{name}.jpg", "wb").write(response.content)
    print(f"Finished Downloading {name}")


url = "https://picsum.photos/1920/1080"

# process = []
#
# for i in range(5):
#     # download(i, url)  # Normal way,downloading one by one
#     p = multiprocessing.Process(target=download, args=[url, i])
#     p.start()
#     process.append(p)
#
# for p in process:
#     p.join()

if __name__ == '__main__':
    with concurrent.futures.ProcessPoolExecutor() as executor:
        l1 = [url for i in range(5)]
        l2 = [i for i in range(5)]
        result = executor.map(download, l1, l2)
        for r in result:
            print(r)
