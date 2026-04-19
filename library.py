app_name = 'library'
version = '0.1.0'
is_active = True
book_count = 0

print(f"{app_name}, {version}")

def create_book(title, year, author, genre="Unknown"):
    book = {
        'title' : title,
        'year' : year,
        'author' : author,
        'genre' : genre,
        'is_read' : False
    }
    return book

def is_classic(book):
    if book['year'] < 1950:
        return True
    else:
        return False

book1 = create_book("O Alquimista", 1988, "Paulo Coelho","quest")

print(is_classic(book1))

library = []

def add_book(book):
    library.append(book)

def remove_book(title):
    for book in library:
        if book['title'] == title:
            library.remove(book)
            return
    print("Book not found")

def all_genres():
    genre = set()
    for book in library:
        genre.add(book['genre'])
    return genre

classic_books = [book['title'] for book in library if book['year'] < 1950]
authors = [book['author'] for book in library]

def book_iterator(genre_filter=None):
    for book in library:
        if genre_filter is None or book['genre'] == genre_filter:
            yield book

import json

def save_library(filename='file.json'):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(library, file, ensure_ascii=False, indent=4)

try:
    with open('file.json', 'r', encoding="utf-8") as file:
        library = json.load(file)
except FileNotFoundError:
    print("No existing file found.")

import os
import sys
import math
import datetime
from datetime import timedelta

now = datetime.datetime.now()
print(f"Current date and time: {now}")

week_later = now + timedelta(days=7)
print(week_later)

class Book:
    def __init__(self, title, year, author, genre, is_read):
        self.title = title
        self.year = year
        self.author = author
        self.genre = genre
        self.is_read = is_read

    def mark_read(self):
        self.is_read = True

    def is_classic(self):
        return self.year < 1950

book1 = Book("O Alquimista", 1988, "Paulo Coelho","quest", True)


class Ebook(Book):
    def __init__(self, title, year, author, genre, is_read, filesize):
        super().__init__(title, year, author, genre, is_read)
        self.filesize = filesize

class AudioBook(Book):
    def __init__(self, title, year, author, genre, is_read, narrator, duration):
        super().__init__(title, year, author, genre, is_read)
        self.narrator = narrator
        self.duration = duration










