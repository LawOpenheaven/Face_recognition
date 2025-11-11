import urllib.request
import tarfile
# URL of the LFW dataset
url = "http://vis-www.cs.umass.edu/lfw/lfw.tgz"
# Download the dataset
urllib.request.urlretrieve(url, "lfw.tgz")
# Extract the dataset
with tarfile.open("lfw.tgz", "r:gz") as tar:
    tar.extractall("lfw") # Extract to a folder named 'lfw'