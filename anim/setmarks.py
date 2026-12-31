# setmarks.py: the moments chosen by eye from the film strips. a start, s blow begins, h blows land, r where each further blow starts again, c way back begins, b end / p peak of a power move
import json
G='/home/claude/g/anim/';A=json.load(open(G+'auto.json'))
E={
'en_egg_atk':'a4 s26 h40 c50 b72','en_post_atk':'a4 s23 h35 c64 b80','en_shoe_atk':'a6 s28 h41 c55 b79','en_scare_atk':'a4 s21 h33 c48 b76','el_dog_atk':'a4 s16 h45 c58 b80',
'el_dog_atk2':'a6 s18 h26,41,60 r33,52 c64 b80','el_wrestler_atk':'a10 s34 h45 c58 b82','el_wrestler_atk2':'a3 s7 h14,32,45 r24,39 c52 b66','boss_jangsanbeom_atk':'a4 s17 h46 c56 b84','boss_jangsanbeom_atk2':'a4 s13 h22,46 r40 c56 b76',
'boss_imugi_atk':'a2 s8 h17 c44 b72','boss_imugi_atk2':'a4 s20 h29,61 r50 c66 b80','en_bride_atk':'a2 s8 h18,41 r31 c50 b72','en_noble_atk':'a10 s21 h31 c50 b78','en_sack_atk':'a3 s12 h34 c50 b80','en_dark_atk':'a5 s14 h22 c48 b70',
'en_tigerghost_atk':'a6 s22 h28 c53 b76','en_rat_atk':'a4 s12 h21,46 r40 c50 b86','el_exec_atk2':'a5 s38 h48 c64 b76','el_yeongno_atk':'a4 s25 h32,57 r51 c62 b84','el_yeongno_atk2':'a6 s29 h40 r34 c56 b78','boss_jeongisu_atk':'a4 s12 h24 c50 b78','boss_jeongisu_atk2':'a4 s20 h50 r41 c56 b76',
'boss_gumiho_atk':'a4 s17 h31 r24 c50 b80','boss_gumiho_atk2':'a8 s36 h50 c60 b80','en_soldier_atk':'a4 s14 h24 r18 c52 b84','en_historian_atk':'a4 s34 h43 c58 b78','en_lady_atk':'a4 s18 h32 r25 c50 b77','en_bell_atk':'a8 s23 h36 c53 b78','en_haetae_atk':'a8 s20 h41 r31 c52 b78',
'en_painter_atk':'a4 s17 h31 r22 c42 b74','el_bulgasari_atk':'a3 s22 h30 c52 b84','el_bulgasari_atk2':'a6 s16 h30 r23 c58 b80','el_gangcheori_atk':'a3 s14 h34 c58 b80','el_gangcheori_atk2':'a5 s12 h28 r22 c55 b80','boss_mukwang_atk':'a3 s8 h18,28,39 r23,33 c58 b80','boss_mukwang_atk2':'a5 s21 h31 c54 b83',
'en_water_atk':'a4 s22 h32 r26 c52 b78','en_wisp_atk':'a4 s12 h43 c54 b80','el_exec_atk':'a4 s16 h30 c50 b72',
'hero_atk':'a4 s14 h25 c44 b66','hero_atk2':'a8 s24 h36 c50 b66','hero_atk3':'a4 s14 h41 c60 b82','hero_stab':'a5 s17 h25 c50 b72','hero_spin':'a4 s14 h28 c52 b74','hero_throw':'a2 s8 h19 c34 b54','hero_ink':'a1 s4 h14 c30 b52',
'el_wrestler_cast':'a1 p28 c45 b58','en_noble_cast':'a2 p21 c38 b56','en_rat_cast':'a2 p12 c38 b56','boss_jangsanbeom_cast':'a2 p20 c42 b57','el_yeongno_cast':'a2 p24 c40 b55','en_haetae_cast':'a2 p20 c38 b53',
'hero_guard':'a5 p11 c44 b49','hero_focus':'a6 p24 c66 b80','hero_dodge':'a5 p17 c36 b48','hero_win':'a3 p18 c60 b84',
}
M={}
for k,v in A.items():M[k]={x:y for x,y in v.items() if x!='rg'}
for k,t in E.items():
    m={}
    for q in t.split():
        x=[int(z) for z in q[1:].split(',')];m[q[0]]=x if q[0] in 'hr' else x[0]
    M[k]=m
json.dump(M,open(G+'marks.json','w'),indent=0);print(len(M))
