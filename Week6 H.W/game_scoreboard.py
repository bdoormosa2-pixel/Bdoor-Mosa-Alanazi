high_score_board = [] 
def record_game(player_name, *round_scores, bonus=0, multiplier=1.0):
    """ player_name: اسم اللاعب
        *round_scores: درجات الجولات (عدد غير محدد لان استخدمنا *)
        bonus: نقاط إضافية
        multiplier:  ضرب للنتيجة النهائية
    """

    global high_score_board  

   
    if len(round_scores) == 0:
        return player_name, 0, 0, "no rounds played"

    
    for score in round_scores:
        if score < 0:
            return player_name, 0, 0, "negative score not allowed"

    
    total_score = sum(round_scores) 

   
    final_score = int((total_score + bonus) * multiplier)

   
    number_of_rounds = len(round_scores)

    high_score_board.append((player_name, final_score))

    sorted_leaderboard = sorted(
        high_score_board,
        key=lambda player_data: player_data[1],
        reverse=True
    )

    for rank, player_data in enumerate(sorted_leaderboard, start=1):

        if player_data == (player_name, final_score):

            if rank == 1:
                status = "high score!"  
            else:
                status = f"rank {rank}"  

            break

    return (
        player_name,     
        number_of_rounds,  
        final_score,      
        status            
    )


# تجارب تشغيل
print(record_game("Sara", 20, 30, 40))
print(record_game("Ali", 10, 20, bonus=10))
print(record_game("Mona", 50, 50, multiplier=1.5))

print("\nLeaderboard:")
print(high_score_board)     