POSITIVE={"ARG","LYS","HIS"}; NEGATIVE={"ASP","GLU"}; HYDROPHOBIC={"ALA","VAL","LEU","ILE","MET","PHE","TRP","PRO"}
def classify_contact(a,b,d):
    if d<=3.5 and ((a in POSITIVE and b in NEGATIVE) or (b in POSITIVE and a in NEGATIVE)): return "possible salt bridge"
    if d<=3.6: return "possible hydrogen bond / polar contact"
    if d<=4.5 and a in HYDROPHOBIC and b in HYDROPHOBIC: return "possible hydrophobic contact"
    return "close contact"
