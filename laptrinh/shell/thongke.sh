#!/bin/bash

FILE="$HOME/luuaanhtuan_2400232/Hoso/tailieu/tonghop.csv"
so_dong=$(wc -l < "$FILE")
so_tu=$(wc -w < "$FILE")

echo "Tong so dong trong file tonghop.csv: $so_dong"
echo "Tong so tu trong file tonghop.csv: $so_tu"
