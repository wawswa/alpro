import csv
import time
from bisect import bisect_left


#load data

def load_csv(filepath):
    try:
        with open(filepath, newline='', encoding='utf-8') as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"File '{filepath}' tidak ditemukan. Pastikan file CSV ada di folder yang sama.")
        exit()

print("Loading datasets...")
movies  = load_csv("movies.csv")
ratings = load_csv("ratings.csv")
tags    = load_csv("tags.csv")
links   = load_csv("links.csv")
print(f"movies  : {len(movies):,} rows")
print(f"ratings : {len(ratings):,} rows")
print(f"tags    : {len(tags):,} rows")
print(f"links   : {len(links):,} rows")

# Sort untuk binary search
movies_sorted  = sorted(movies,  key=lambda x: int(x['movieId']))
ratings_sorted = sorted(ratings, key=lambda x: int(x['movieId']))
links_sorted   = sorted(links,   key=lambda x: int(x['movieId']))
print("Data siap.\n")


#linear seardch

def linear_search_by_title(keyword):
    keyword = keyword.lower()
    results, comparisons = [], 0
    for movie in movies:
        comparisons += 1
        if keyword in movie['title'].lower():
            results.append(movie)
    return results, comparisons

def linear_search_by_genre(genre):
    genre = genre.lower()
    results, comparisons = [], 0
    for movie in movies:
        comparisons += 1
        if genre in movie['genres'].lower():
            results.append(movie)
    return results, comparisons

def linear_search_ratings_by_user(user_id):
    results, comparisons = [], 0
    for row in ratings:
        comparisons += 1
        if row['userId'] == user_id:
            results.append(row)
    return results, comparisons

def linear_search_tags_by_keyword(keyword):
    keyword = keyword.lower()
    results, comparisons = [], 0
    for row in tags:
        comparisons += 1
        if keyword in row['tag'].lower():
            results.append(row)
    return results, comparisons


#binary search

def binary_search_by_movie_id(target_id):
    low, high, comparisons = 0, len(movies_sorted) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_id = int(movies_sorted[mid]['movieId'])
        if mid_id == target_id:
            return movies_sorted[mid], comparisons
        elif mid_id < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None, comparisons

def binary_search_ratings_by_movie_id(target_movie_id):
    movie_ids = [int(r['movieId']) for r in ratings_sorted]
    idx = bisect_left(movie_ids, target_movie_id)
    comparisons = idx.bit_length()
    results = []
    while idx < len(ratings_sorted) and int(ratings_sorted[idx]['movieId']) == target_movie_id:
        results.append(ratings_sorted[idx])
        idx += 1
    return results, comparisons

def binary_search_links_by_movie_id(target_id):
    low, high, comparisons = 0, len(links_sorted) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_id = int(links_sorted[mid]['movieId'])
        if mid_id == target_id:
            return links_sorted[mid], comparisons
        elif mid_id < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None, comparisons

def print_separator():
    print("─" * 55)

def print_stats(comparisons, elapsed_ms, total):
    print(f"Ditemukan   : {total} hasil")
    print(f"Perbandingan: {comparisons:,}x")
    print(f"Waktu       : {elapsed_ms:.4f} ms")

def print_movie(m):
    print(f"[{m['movieId']:>6}] {m['title']}")
    print(f"          Genre : {m['genres']}")

def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Masukkan angka yang valid!")



def run_test_cases():
    print("\n" + "=" * 60)
    print("  INPUT TEST CASE MANUAL")
    print("  (kosongkan + Enter = pakai nilai default)")
    print("=" * 60)

    val = input("  Keyword judul   [default: toy]        : ").strip()
    tc_title = val if val else "toy"

    val = input("  Genre           [default: Animation]  : ").strip()
    tc_genre = val if val else "Animation"

    val = input("  User ID         [default: 1]          : ").strip()
    tc_user = val if val else "1"

    val = input("  Keyword tag     [default: funny]      : ").strip()
    tc_tag = val if val else "funny"

    val = input("  Movie ID        [default: 1]          : ").strip()
    tc_id = int(val) if val.isdigit() else 1

    print("\n" + "=" * 60)
    print("  MENJALANKAN TEST CASE...")
    print(f"  keyword judul : '{tc_title}'")
    print(f"  genre         : '{tc_genre}'")
    print(f"  userId        : '{tc_user}'")
    print(f"  tag keyword   : '{tc_tag}'")
    print(f"  movieId       : {tc_id}")
    print("=" * 60)

    summary = []

    # [1] Linear: judul
    t0 = time.perf_counter()
    res, comps = linear_search_by_title(tc_title)
    elapsed = (time.perf_counter() - t0) * 1000
    summary.append((f"Judul '{tc_title}'", "Linear", len(res), comps, elapsed))
    print(f"\n[1] Linear Search — Judul mengandung '{tc_title}'")
    print_separator()
    print_stats(comps, elapsed, len(res))
    for m in res[:3]: print_movie(m)
    if len(res) > 3: print(f"    ... dan {len(res)-3} lainnya")

    # [2] Linear: genre
    t0 = time.perf_counter()
    res, comps = linear_search_by_genre(tc_genre)
    elapsed = (time.perf_counter() - t0) * 1000
    summary.append((f"Genre '{tc_genre}'", "Linear", len(res), comps, elapsed))
    print(f"\n[2] Linear Search — Genre '{tc_genre}'")
    print_separator()
    print_stats(comps, elapsed, len(res))
    for m in res[:3]: print_movie(m)

    # [3] Linear: rating by user
    t0 = time.perf_counter()
    res, comps = linear_search_ratings_by_user(tc_user)
    elapsed = (time.perf_counter() - t0) * 1000
    avg = sum(float(r['rating']) for r in res) / len(res) if res else 0
    summary.append((f"Rating userId={tc_user}", "Linear", len(res), comps, elapsed))
    print(f"\n[3] Linear Search — Ratings userId={tc_user}")
    print_separator()
    print_stats(comps, elapsed, len(res))
    if res:
        print(f"    Rata-rata rating: {avg:.2f}")
        for r in res[:3]: print(f"    → movieId={r['movieId']}  rating={r['rating']}")
    else:
        print("    User ID tidak ditemukan.")

    # [4] Linear: tag
    t0 = time.perf_counter()
    res, comps = linear_search_tags_by_keyword(tc_tag)
    elapsed = (time.perf_counter() - t0) * 1000
    summary.append((f"Tag '{tc_tag}'", "Linear", len(res), comps, elapsed))
    print(f"\n[4] Linear Search — Tag '{tc_tag}'")
    print_separator()
    print_stats(comps, elapsed, len(res))
    for t in res[:3]: print(f"    → movieId={t['movieId']}  tag='{t['tag']}'")

    # [5] Binary: movie by id
    t0 = time.perf_counter()
    res, comps = binary_search_by_movie_id(tc_id)
    elapsed = (time.perf_counter() - t0) * 1000
    summary.append((f"Movie ID={tc_id}", "Binary", 1 if res else 0, comps, elapsed))
    print(f"\n[5] Binary Search — movieId={tc_id}")
    print_separator()
    print_stats(comps, elapsed, 1 if res else 0)
    if res: print_movie(res)
    else: print("    Movie ID tidak ditemukan.")

    # [6] Binary: rating by movie id
    t0 = time.perf_counter()
    res, comps = binary_search_ratings_by_movie_id(tc_id)
    elapsed = (time.perf_counter() - t0) * 1000
    avg = sum(float(r['rating']) for r in res) / len(res) if res else 0
    summary.append((f"Rating movieId={tc_id}", "Binary", len(res), comps, elapsed))
    print(f"\n[6] Binary Search — Ratings movieId={tc_id}")
    print_separator()
    print_stats(comps, elapsed, len(res))
    if res:
        print(f"    Rata-rata rating: {avg:.2f}")
        for r in res[:3]: print(f"    → userId={r['userId']}  rating={r['rating']}")
    else:
        print("    Movie ID tidak ditemukan di ratings.")

    # [7] Binary: link by movie id
    t0 = time.perf_counter()
    res, comps = binary_search_links_by_movie_id(tc_id)
    elapsed = (time.perf_counter() - t0) * 1000
    summary.append((f"Link movieId={tc_id}", "Binary", 1 if res else 0, comps, elapsed))
    print(f"\n[7] Binary Search — Link movieId={tc_id}")
    print_separator()
    print_stats(comps, elapsed, 1 if res else 0)
    if res:
        print(f"    imdbId : tt{res['imdbId']}")
        print(f"    tmdbId : {res['tmdbId']}")
    else:
        print("    Movie ID tidak ditemukan di links.")

    # [8] Perbandingan linear vs binary (movie id)
    t0 = time.perf_counter()
    found_lin, comps_lin = None, 0
    for m in movies:
        comps_lin += 1
        if int(m['movieId']) == tc_id:
            found_lin = m
            break
    time_lin = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    found_bin, comps_bin = binary_search_by_movie_id(tc_id)
    time_bin = (time.perf_counter() - t0) * 1000

    print(f"\n[8] Perbandingan Linear vs Binary — movieId={tc_id}")
    print_separator()
    found = found_lin or found_bin
    if found: print_movie(found)
    else: print("    Movie ID tidak ditemukan.")
    print(f"\n    {'Metode':<20} {'Perbandingan':>14} {'Waktu (ms)':>12}")
    print(f"    {'─'*20} {'─'*14} {'─'*12}")
    print(f"    {'Linear Search':<20} {comps_lin:>14,} {time_lin:>12.4f}")
    print(f"    {'Binary Search':<20} {comps_bin:>14,} {time_bin:>12.4f}")
    if comps_bin > 0:
        print(f"    => Binary {comps_lin // comps_bin}x lebih sedikit perbandingan")

    # Ringkasan tabel
    print("\n" + "=" * 60)
    print("  RINGKASAN SEMUA TEST CASE")
    print("=" * 60)
    print(f"  {'No':<3} {'Test Case':<24} {'Metode':<8} {'Hasil':>7} {'Perband.':>10} {'Waktu(ms)':>11}")
    print(f"  {'─'*3} {'─'*24} {'─'*8} {'─'*7} {'─'*10} {'─'*11}")
    for i, (label, metode, ditemukan, comps, waktu) in enumerate(summary, 1):
        print(f"  {i:<3} {label:<24} {metode:<8} {ditemukan:>7} {comps:>10,} {waktu:>11.4f}")
    print("=" * 60)

    again = input("\nJalankan test case lagi? (y/n): ").strip().lower()
    if again == 'y':
        run_test_cases()
    else:
        input("Tekan Enter untuk masuk ke menu interaktif...")

run_test_cases()

#menu

MENU = """
LINEAR SEARCH
1. Cari film berdasarkan Judul
2. Cari film berdasarkan Genre
3. Cari Rating berdasarkan User ID
4. Cari Tag berdasarkan Keyword
BINARY SEARCH
5. Cari film berdasarkan Movie ID
6. Cari Rating berdasarkan Movie ID
7. Cari Link (IMDB/TMDB) berdasarkan Movie ID

8. Perbandingan Linear vs Binary Search
9. Jalankan Test Case Manual
0. Keluar

"""

while True:
    print(MENU)
    choice = input("Pilih menu (0-9): ").strip()

    #linear cari jdl
    if choice == "1":
        keyword = input("Masukkan keyword judul: ").strip()
        if not keyword:
            print("Keyword tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_by_title(keyword)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Judul mengandung '{keyword}'")
        print_stats(comps, elapsed, len(results))
        if results:
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for m in results[:n]:
                print_movie(m)
        else:
            print("Film tidak ditemukan.")

    # genre
    elif choice == "2":
        genre = input(" Masukkan genre (contoh: Action, Comedy, Drama): ").strip()
        if not genre:
            print("Genre tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_by_genre(genre)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Genre '{genre}'")
        print_stats(comps, elapsed, len(results))
        if results:
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for m in results[:n]:
                print_movie(m)
        else:
            print("Genre tidak ditemukan.")

    # rating by user id
    elif choice == "3":
        user_id = input("Masukkan User ID: ").strip()
        if not user_id:
            print("User ID tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_ratings_by_user(user_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Ratings oleh userId = {user_id}")
        print_stats(comps, elapsed, len(results))
        if results:
            avg = sum(float(r['rating']) for r in results) / len(results)
            print(f"   ⭐ Rata-rata rating : {avg:.2f}")
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for r in results[:n]:
                print(f"   → movieId={r['movieId']}  rating={r['rating']}")
        else:
            print("User ID tidak ditemukan.")

    # cari tag
    elif choice == "4":
        keyword = input("Masukkan keyword tag: ").strip()
        if not keyword:
            print("Keyword tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_tags_by_keyword(keyword)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Tag mengandung '{keyword}'")
        print_stats(comps, elapsed, len(results))
        if results:
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for t in results[:n]:
                print(f"   → movieId={t['movieId']}  tag='{t['tag']}'  userId={t['userId']}")
        else:
            print(" Tag tidak ditemukan.")

    # binary movie by id 5
    elif choice == "5":
        movie_id = input_int("Masukkan Movie ID: ")
        print_separator()
        t0 = time.perf_counter()
        result, comps = binary_search_by_movie_id(movie_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [BINARY SEARCH] movieId = {movie_id}")
        print_stats(comps, elapsed, 1 if result else 0)
        if result:
            print()
            print_movie(result)
        else:
            print("Movie ID tidak ditemukan.")

    #rating by movie id 6
    elif choice == "6":
        movie_id = input_int("Masukkan Movie ID: ")
        print_separator()
        t0 = time.perf_counter()
        results, comps = binary_search_ratings_by_movie_id(movie_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [BINARY SEARCH] Ratings untuk movieId = {movie_id}")
        print_stats(comps, elapsed, len(results))
        if results:
            avg = sum(float(r['rating']) for r in results) / len(results)
            print(f"   ⭐ Rata-rata rating : {avg:.2f}")
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for r in results[:n]:
                print(f"   → userId={r['userId']}  rating={r['rating']}")
        else:
            print(" Movie ID tidak ditemukan di ratings.")

    # link by movie id 7
    elif choice == "7":
        movie_id = input_int("Masukkan Movie ID: ")
        print_separator()
        t0 = time.perf_counter()
        result, comps = binary_search_links_by_movie_id(movie_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [BINARY SEARCH] Link untuk movieId = {movie_id}")
        print_stats(comps, elapsed, 1 if result else 0)
        if result:
            print(f"imdbId : tt{result['imdbId']}  → https://www.imdb.com/title/tt{result['imdbId']}")
            print(f"tmdbId : {result['tmdbId']}    → https://www.themoviedb.org/movie/{result['tmdbId']}")
        else:
            print("Movie ID tidak ditemukan di links.")

    # perb
    elif choice == "8":
        movie_id = input_int("Masukkan Movie ID untuk dibandingkan: ")
        print_separator()

        # Linear
        t0 = time.perf_counter()
        result_lin, comps_lin = None, 0
        for m in movies:
            comps_lin += 1
            if int(m['movieId']) == movie_id:
                result_lin = m
                break
        time_lin = (time.perf_counter() - t0) * 1000

        # Binary
        t0 = time.perf_counter()
        result_bin, comps_bin = binary_search_by_movie_id(movie_id)
        time_bin = (time.perf_counter() - t0) * 1000

        found = result_lin or result_bin
        print(f"\n   [PERBANDINGAN] movieId = {movie_id}")
        if found:
            print_movie(found)
        else:
            print("Movie ID tidak ditemukan.")

        print(f"\n   {'Metode':<20} {'Perbandingan':>14} {'Waktu (ms)':>12}")
        print(f"   {'─'*20} {'─'*14} {'─'*12}")
        print(f"   {'Linear Search':<20} {comps_lin:>14,} {time_lin:>12.4f}")
        print(f"   {'Binary Search':<20} {comps_bin:>14,} {time_bin:>12.4f}")

        if comps_bin > 0:
            print(f"")

    # keluar
    elif choice == "0":
        print("\ngbye!\n")
        break

    elif choice == "9":
        run_test_cases()

    else:
        print("Pilihan tidak valid, coba lagi.")

run_test_cases()

#menu

MENU = """
LINEAR SEARCH
1. Cari film berdasarkan Judul
2. Cari film berdasarkan Genre
3. Cari Rating berdasarkan User ID
4. Cari Tag berdasarkan Keyword
BINARY SEARCH
5. Cari film berdasarkan Movie ID
6. Cari Rating berdasarkan Movie ID
7. Cari Link (IMDB/TMDB) berdasarkan Movie ID

8. Perbandingan Linear vs Binary Search
9. Jalankan Test Case Manual
0. Keluar

"""

while True:
    print(MENU)
    choice = input("Pilih menu (0-9): ").strip()

    #linear cari jdl
    if choice == "1":
        keyword = input("Masukkan keyword judul: ").strip()
        if not keyword:
            print("Keyword tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_by_title(keyword)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Judul mengandung '{keyword}'")
        print_stats(comps, elapsed, len(results))
        if results:
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for m in results[:n]:
                print_movie(m)
        else:
            print("Film tidak ditemukan.")

    # genre
    elif choice == "2":
        genre = input(" Masukkan genre (contoh: Action, Comedy, Drama): ").strip()
        if not genre:
            print("Genre tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_by_genre(genre)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Genre '{genre}'")
        print_stats(comps, elapsed, len(results))
        if results:
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for m in results[:n]:
                print_movie(m)
        else:
            print("Genre tidak ditemukan.")

    # rating by user id
    elif choice == "3":
        user_id = input("Masukkan User ID: ").strip()
        if not user_id:
            print("User ID tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_ratings_by_user(user_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Ratings oleh userId = {user_id}")
        print_stats(comps, elapsed, len(results))
        if results:
            avg = sum(float(r['rating']) for r in results) / len(results)
            print(f"   ⭐ Rata-rata rating : {avg:.2f}")
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for r in results[:n]:
                print(f"   → movieId={r['movieId']}  rating={r['rating']}")
        else:
            print("User ID tidak ditemukan.")

    # cari tag
    elif choice == "4":
        keyword = input("Masukkan keyword tag: ").strip()
        if not keyword:
            print("Keyword tidak boleh kosong."); continue
        print_separator()
        t0 = time.perf_counter()
        results, comps = linear_search_tags_by_keyword(keyword)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [LINEAR SEARCH] Tag mengandung '{keyword}'")
        print_stats(comps, elapsed, len(results))
        if results:
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for t in results[:n]:
                print(f"   → movieId={t['movieId']}  tag='{t['tag']}'  userId={t['userId']}")
        else:
            print(" Tag tidak ditemukan.")

    # binary movie by id 5
    elif choice == "5":
        movie_id = input_int("Masukkan Movie ID: ")
        print_separator()
        t0 = time.perf_counter()
        result, comps = binary_search_by_movie_id(movie_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [BINARY SEARCH] movieId = {movie_id}")
        print_stats(comps, elapsed, 1 if result else 0)
        if result:
            print()
            print_movie(result)
        else:
            print("Movie ID tidak ditemukan.")

    #rating by movie id 6
    elif choice == "6":
        movie_id = input_int("Masukkan Movie ID: ")
        print_separator()
        t0 = time.perf_counter()
        results, comps = binary_search_ratings_by_movie_id(movie_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [BINARY SEARCH] Ratings untuk movieId = {movie_id}")
        print_stats(comps, elapsed, len(results))
        if results:
            avg = sum(float(r['rating']) for r in results) / len(results)
            print(f"   ⭐ Rata-rata rating : {avg:.2f}")
            show = input(f"\n   Tampilkan berapa hasil? (max {len(results)}): ").strip()
            n = int(show) if show.isdigit() else 5
            print()
            for r in results[:n]:
                print(f"   → userId={r['userId']}  rating={r['rating']}")
        else:
            print(" Movie ID tidak ditemukan di ratings.")

    # link by movie id 7
    elif choice == "7":
        movie_id = input_int("Masukkan Movie ID: ")
        print_separator()
        t0 = time.perf_counter()
        result, comps = binary_search_links_by_movie_id(movie_id)
        elapsed = (time.perf_counter() - t0) * 1000
        print(f"\n   [BINARY SEARCH] Link untuk movieId = {movie_id}")
        print_stats(comps, elapsed, 1 if result else 0)
        if result:
            print(f"imdbId : tt{result['imdbId']}  → https://www.imdb.com/title/tt{result['imdbId']}")
            print(f"tmdbId : {result['tmdbId']}    → https://www.themoviedb.org/movie/{result['tmdbId']}")
        else:
            print("Movie ID tidak ditemukan di links.")

    # perb
    elif choice == "8":
        movie_id = input_int("Masukkan Movie ID untuk dibandingkan: ")
        print_separator()

        # Linear
        t0 = time.perf_counter()
        result_lin, comps_lin = None, 0
        for m in movies:
            comps_lin += 1
            if int(m['movieId']) == movie_id:
                result_lin = m
                break
        time_lin = (time.perf_counter() - t0) * 1000

        # Binary
        t0 = time.perf_counter()
        result_bin, comps_bin = binary_search_by_movie_id(movie_id)
        time_bin = (time.perf_counter() - t0) * 1000

        found = result_lin or result_bin
        print(f"\n   [PERBANDINGAN] movieId = {movie_id}")
        if found:
            print_movie(found)
        else:
            print("Movie ID tidak ditemukan.")

        print(f"\n   {'Metode':<20} {'Perbandingan':>14} {'Waktu (ms)':>12}")
        print(f"   {'─'*20} {'─'*14} {'─'*12}")
        print(f"   {'Linear Search':<20} {comps_lin:>14,} {time_lin:>12.4f}")
        print(f"   {'Binary Search':<20} {comps_bin:>14,} {time_bin:>12.4f}")

        if comps_bin > 0:
            print(f"")

    # keluar
    elif choice == "0":
        print("\ngbye!\n")
        break

    elif choice == "9":
        run_test_cases()

    else:
        print("Pilihan tidak valid, coba lagi.")
