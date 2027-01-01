# Colours of every theme. fg soft dim: text, from strong to quiet. acc: main colour. cmd: typed commands. low: needs attention.
# ansi: red green yellow blue purple cyan. Weak ones are strengthened by build.py until they can be read.
def T(**k): return k
THEMES={
'orbit':T(bg='000000',fg='F1EDE4',soft='C9C4B8',dim='9C978C',acc='FF8A3D',cmd='FF9E5C',surface='17161A',off='35333A',rail='4F4B55',low='FF9A8E',light=0,ansi=['F0605A','9CC98A','F6A55C','7FB7D4','B9A2EA','7CC4C4']),
'redline':T(bg='0D0E11',fg='F4F4F2',soft='C9CBD0',dim='9A9DA6',acc='FF3B46',cmd='FFFFFF',surface='1F2127',off='3A3D46',rail='4A4E59',low='FFB02E',light=0,ansi=['FF6A6A','8FD694','FFC14A','7FB4FF','D79BEF','7FDBE0']),
'blueprint':T(bg='123C78',fg='F2F7FF',soft='D3E3F8',dim='AFCAED',acc='FFFFFF',cmd='FFE08A',surface='0E2F60',off='4877B4',rail='7FA8DC',low='FFD25E',light=0,ansi=['FFB0A8','B4EBBA','FFE08A','B4D2FF','DCCBFF','A6EEF7']),
'touge':T(bg='0C2B33',fg='EAF6F3',soft='BFD9D6',dim='93B7B6',acc='FFD98A',cmd='FFD98A',surface='08212A',off='2B5560',rail='3F6E78',low='FF8A7C',light=0,ansi=['FF8A7C','9FDCB0','FFD98A','93C8F0','D3B4E8','8FE0DC']),
'truckart':T(bg='4A0E22',fg='FFF3DC',soft='F2D6B6',dim='DDAF98',acc='FFC81F',cmd='FFC81F',surface='330816',off='7A2F42',rail='A0475A',low='FF9B6A',light=0,ansi=['FF9384','A5DC86','FFC81F','9CC6FF','FF9CC4','6FE0C8']),
'motherboard':T(bg='0B3B2A',fg='EFFAF2',soft='C5DECF',dim='9AC2AC',acc='F0C04F',cmd='F0C04F',surface='072619',off='2E6B52',rail='A98436',low='FF9C88',light=0,ansi=['FF9C88','A6E8A0','F0C04F','9CCBF5','DDB8F0','86E4D4']),
'printout':T(bg='F8F6EC',fg='23262B',soft='454A52',dim='646A74',acc='1F5FA8',cmd='1F5FA8',surface='E3EBDD',off='AEBBA9',rail='9AA596',low='BF2A2D',light=1,ansi=['BF2A2D','2A6F3C','855800','1F5FA8','7A3A94','1A6C77']),
'chalkboard':T(bg='2B3B36',fg='F3F1E8',soft='D3D8CF',dim='ABB9B0',acc='FFE38A',cmd='FFE38A',surface='22302B',off='52675F',rail='6F857C',low='FFA69A',light=0,ansi=['FFA69A','B2E0B0','FFE38A','A6D8F2','F7B8C6','A0E4DA']),
'pocket':T(bg='A3BC2C',fg='0C2E0D',soft='1C4417',dim='2C5320',acc='0C2E0D',cmd='0C2E0D',surface='8DA826',off='7F9A22',rail='3F6420',low='7A1F10',light=1,ansi=['7A1F10','14501C','584200','123F68','52205F','0D4F4A']),
'mecha':T(bg='1C1135',fg='F1ECFF',soft='CDC2EC',dim='A597D0',acc='A8FF3E',cmd='A8FF3E',surface='120A26',off='46357A',rail='FF7A1A',low='FF7A6A',light=0,ansi=['FF7A6A','A8FF3E','FFB04A','9DB4FF','D6A0FF','7CEBE0']),
'kapow':T(bg='FFD11A',fg='141414',soft='3A3208',dim='564A06',acc='B80022',cmd='0046C7',surface='FFFFFF',off='E0A800',rail='141414',low='B80022',light=1,ansi=['B80022','0B6330','704500','0046C7','7A1FA2','005C68']),
'mochi':T(bg='FFE1EA',fg='5A2438',soft='7A4358',dim='8E5268',acc='C42A63',cmd='C42A63',surface='FFF6F9',off='F7B7CB',rail='F2A0BA',low='B3261E',light=1,ansi=['B3261E','2B6E4F','855600','3F5FAF','8A3FA0','1C6872']),
'boba':T(bg='F1DFC8',fg='43261A',soft='64432F',dim='7A573F',acc='97480F',cmd='97480F',surface='FBF3E6',off='D3B794',rail='C9A67E',low='B0302A',light=1,ansi=['B0302A','44702A','835200','2F5F96','7C4596','1C6A68']),
'groove':T(bg='2C1611',fg='FBE9CB',soft='E0C49F',dim='BD9C7F',acc='F59A2A',cmd='F6B73C',surface='1E0E0A',off='5C3A2C',rail='7A4A36',low='FF8F70',light=0,ansi=['FF8F70','A9CF84','F6B73C','8FC3D8','EBA0B4','67CDBB']),
'ukiyo':T(bg='F0E4CC',fg='17304F',soft='34496A',dim='56667E',acc='B9301A',cmd='1B4F86',surface='E2D3B2',off='B5BFBC',rail='7C9FB3',low='B9301A',light=1,ansi=['B9301A','2F6B45','7D5600','1B4F86','75408C','17666E']),
'station':T(bg='DCEAE8',fg='1D3138',soft='3A525A',dim='4C636B',acc='0B6E60',cmd='0B6E60',surface='C6D9D6',off='A9C0BF',rail='7C979B',low='A8321F',light=1,ansi=['A8321F','1F6B3F','7A5200','23598F','7A3F8C','0F666B']),
'cassette':T(bg='E6DFF3',fg='2A2344',soft='463E66',dim='595178',acc='B0381F',cmd='5A35A6',surface='D4CAE9',off='BBB0D6',rail='8E83B2',low='A8232B',light=1,ansi=['A8232B','1F6B45','7D4F00','2F5AA6','8A3A96','0F666B']),
}
