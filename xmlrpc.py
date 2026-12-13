"""
Author: Muhammed Efe <interr> Erdoğan, erdoganefe400@gmail.com
"""

import urllib.request
import argparse

def xmlrpc(url, method, params, maxReadSize):
    payload = f'<?xml version="1.0"?><methodCall><methodName>{method}</methodName>{params}</methodCall>'

    request = urllib.request.Request(url, data=payload.encode("utf-8"), headers={
            "Content-Type": "text/xml",
            "User-Agent": "Mozilla/5.0",
        }, method="POST")

    try:
        with urllib.request.urlopen(request, timeout=10) as req:
            return req.status, req.read(maxReadSize).decode("utf-8")
    except Exception as e:
        print(e)
        return None, ""

def listUrls(fileName, list):
    with open(fileName, "r", encoding="utf-8") as links:
        for link in links:
            link = link.strip()
            if link:
                list.append(link)

def writeUrls(fileName, list):
    count = 0
    with open(fileName, "w", encoding="utf-8") as linkFile:
        for link in list:
            count += 1
            linkFile.write(link + "\n")
        print(f"{count} xmlrpc links are working!")
        print(f"Working ones wrote at {fileName}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="xmlrpc checker")
    parser.add_argument("file", help="File to read links")
    parser.add_argument("--xmlrpc-file", default="xmlrpc.txt", help="File to write working xmlrpc links")
    args = parser.parse_args()

    file = args.file
    xmlrpcFile = args.xmlrpc_file
    urls = []
    yoink = set()
    maxReadSize = 5 * 1024 * 1024

    listUrls(file, urls)
    for url in urls:
        code, body = xmlrpc(url, "demo.sayHello", "<params></params>", maxReadSize)
        print(f"[sayHello] {url}: HTTP {code}")
        if "Hello!" in body:
            print(f"[FOUND] xmlrpc works! {url}")
            yoink.add(url)

    writeUrls(xmlrpcFile, yoink)