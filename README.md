# AI-Powered Smart Attendance System

## Overview

An AI-based attendance management system using YOLOv8 and OpenCV for automated person detection and attendance tracking.

The system uses FastAPI as backend and SQLite for storing attendance records.

## Features

- Real-time person detection using YOLOv8
- Computer vision processing using OpenCV
- Automated attendance marking
- FastAPI REST API backend
- SQLite database integration
- Offline-first architecture

## Technologies Used

- Python
- YOLOv8
- OpenCV
- FastAPI
- SQLite

## Project Structure

AI-Smart-Attendance-System

backend/
models/
static/
requirements.txt
README.md

## Installation

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn backend.main:app --reload

## Future Improvements

- Attendance analytics dashboard
- Cloud database integration
- Mobile application support
