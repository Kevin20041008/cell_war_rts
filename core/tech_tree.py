from core.tech_node import TechNode

BRANCH_COLORS = {
    "growth": (80,200,80),
    "combat": (200,80,80),
    "mobility": (80,80,200),
    "resistance": (160,80,200),
    "perception": (230,200,80)
}

def create_tech_tree():
    nodes = {}

    tech_list = [
        ("growth_1","Growth I","+10% 扩张","growth",0,40,[],("expand_speed",0.10)),
        ("growth_2","Growth II","资源+5%","growth",1,50,["growth_1"],("resource_mult",0.05)),
        ("photosyn","光合作用","营养翻倍","growth",2,70,["growth_2"],("nutrient_mult",2)),
        ("growth_3","Growth III","扩张范围+1","growth",3,80,["photosyn"],("expand_range",1)),
        ("adapt_1","适应I","采集+20%","growth",4,100,["growth_3"],("harvest",0.20)),
        ("adapt_2","适应II","回血+0.5","growth",5,120,["adapt_1"],("regen",0.5)),
        ("hypert","肥大化","HP+15%","growth",6,140,["adapt_2"],("hp_mult",0.15)),
        ("overgr","过生长","建造×2","growth",7,150,["hypert"],("build_speed",2.0)),

        ("combat_1","Combat I","攻击+1","combat",0,40,[],("atk",1)),
        ("blade","Blade","解锁切割者","combat",1,60,["combat_1"],("unlock_unit","slicer")),
        ("combat_2","Combat II","暴击+10%","combat",2,80,["blade"],("crit",0.10)),
        ("pierce","Pierce","穿透","combat",3,100,["combat_2"],("pierce",True)),
        ("explosive","爆裂细胞","溅射","combat",4,110,["pierce"],("splash",True)),
        ("combat_3","Combat III","攻速+15%","combat",5,130,["explosive"],("atk_speed",0.15)),
        ("adaptive_wpn","适应武装","攻击+2","combat",6,150,["combat_3"],("atk",2)),
        ("war_machine","WarMachine","解锁远程炮塔","combat",7,200,["adaptive_wpn"],("unlock_unit","war_machine")),

        ("mob_1","Mobility I","速度+10%","mobility",0,40,[],("speed",0.10)),
        ("agile","灵活","闪避+5%","mobility",1,60,["mob_1"],("evade",0.05)),
        ("mob_2","Mobility II","速度+20%","mobility",2,80,["agile"],("speed",0.20)),
        ("phase","相位细胞","穿越友军","mobility",3,100,["mob_2"],("no_collision",True)),
        ("rapid_split","快速分裂","自动复制","mobility",4,110,["phase"],("auto_spawn_fast",True)),
        ("mob_3","Mobility III","速度+30%","mobility",5,130,["rapid_split"],("speed",0.30)),
        ("blink","Blink","瞬移","mobility",6,160,["mob_3"],("unlock_skill","blink")),
        ("quantum","量子漂移","闪避+20%","mobility",7,180,["blink"],("evade",0.20)),

        ("res_1","Resistance I","抗生素-50%","resistance",0,40,[],("ab_resist",0.5)),
        ("tox_shield","毒素盾","护盾","resistance",1,70,["res_1"],("shield",True)),
        ("res_2","Resistance II","免疫1次","resistance",2,90,["tox_shield"],("ab_immunity",1)),
        ("therm","热护膜","环境免疫","resistance",3,110,["res_2"],("env_immunity",True)),
        ("res_3","Resistance III","HP+20%","resistance",4,130,["therm"],("hp_mult",0.20)),
        ("bioshield","生物护盾","抗性+30%","resistance",5,150,["res_3"],("resist_mult",0.30)),
        ("ward","细胞守卫","复活1次","resistance",6,200,["bioshield"],("team_revive",True)),
        ("abs_res","究极抗性","完全免疫","resistance",7,250,["ward"],("ab_immunity",999)),

        ("perc_1","感知I","视野+1","perception",0,40,[],("vision",1)),
        ("neuron","神经网","侦测隐匿","perception",1,60,["perc_1"],("detect",True)),
        ("perc_2","感知II","命中+10%","perception",2,80,["neuron"],("hit",0.10)),
        ("collective","集体智能","AI协作","perception",3,100,["perc_2"],("ai_coord",True)),
        ("perc_3","感知III","视野+2","perception",4,120,["collective"],("vision",2)),
        ("relay","指挥节点","反应速度+20%","perception",5,150,["perc_3"],("reaction",0.20)),
        ("mind_net","精神网络","群体Buff","perception",6,180,["relay"],("unlock_skill","mind_net")),
        ("hive_con","蜂群意识","全属性+5%","perception",7,250,["mind_net"],("global_buff",0.05)),
    ]

    for key, name, desc, branch, stage, cost, pre, effect in tech_list:
        node = TechNode(key, name, desc, branch, cost, pre, effect)
        node.x = stage
        node.y = ["growth", "combat", "mobility", "resistance", "perception"].index(branch)
        nodes[key] = node

    return nodes
