"""
OC群像剧场系统 - 业务逻辑服务
"""
import uuid
from typing import Dict, List, Optional
from datetime import datetime
from models import World, Character, Location, WorldCreateRequest, CharacterCreateRequest


class WorldService:
    """世界管理服务"""
    
    def __init__(self):
        # 使用内存存储（简化版）
        self.worlds: Dict[str, World] = {}
        self.characters: Dict[str, Character] = {}
        self.world_templates = self._init_world_templates()
    
    def _init_world_templates(self) -> List[Dict]:
        """初始化世界模板"""
        return [
            {
                "id": "medieval_empire",
                "name": "中世纪帝国",
                "description": "一个充满权力斗争、骑士与公主的中世纪王国",
                "core_conflict": "王权岌岌可危，各方势力争夺王位",
                "default_locations": [
                    {"id": "palace", "name": "王宫", "description": "国王的居所，权力的中心"},
                    {"id": "council_hall", "name": "议事厅", "description": "贵族们商讨国家大事的地方"},
                    {"id": "market_square", "name": "广场", "description": "民众聚集的市场广场"},
                    {"id": "slums", "name": "贫民窟", "description": "城市边缘的贫民区"}
                ]
            },
            {
                "id": "cyberpunk_city",
                "name": "赛博朋克都市",
                "description": "霓虹灯下的未来都市，科技与人性交织",
                "core_conflict": "两大公司正在火并，控制权争夺激烈",
                "default_locations": [
                    {"id": "corp_tower", "name": "公司大厦", "description": "巨型企业的总部"},
                    {"id": "neon_street", "name": "霓虹街", "description": "灯红酒绿的商业街"},
                    {"id": "underground", "name": "地下黑市", "description": "见不得光的交易场所"},
                    {"id": "residential_block", "name": "居民区", "description": "普通人居住的密集楼区"}
                ]
            },
            {
                "id": "magic_academy",
                "name": "魔法学院",
                "description": "古老的魔法学院，隐藏着不为人知的秘密",
                "core_conflict": "学院内部派系斗争，魔法力量的争夺",
                "default_locations": [
                    {"id": "grand_library", "name": "大图书馆", "description": "收藏着无数魔法典籍"},
                    {"id": "training_ground", "name": "训练场", "description": "学生们练习魔法的地方"},
                    {"id": "tower", "name": "高塔", "description": "学院最高建筑，院长办公室"},
                    {"id": "dormitory", "name": "宿舍区", "description": "学生们居住的地方"}
                ]
            },
            {
                "id": "steampunk_world",
                "name": "蒸汽朋克世界",
                "description": "蒸汽朋克风格的工业革命时代，机械与魔法共存",
                "core_conflict": "工业革命引发社会变革，传统与革新激烈冲突",
                "default_locations": [
                    {"id": "factory", "name": "工厂", "description": "巨大的蒸汽动力工厂"},
                    {"id": "airship_port", "name": "飞艇港口", "description": "飞艇起降的空中港口"},
                    {"id": "clockwork_city", "name": "机械城", "description": "由齿轮和蒸汽驱动的城市"},
                    {"id": "underground_railway", "name": "地下铁路", "description": "连接城市各处的蒸汽铁路"}
                ]
            },
            {
                "id": "post_apocalypse",
                "name": "末日废土",
                "description": "末日后重建的废土世界，生存是唯一法则",
                "core_conflict": "资源枯竭，各方为生存而战",
                "default_locations": [
                    {"id": "settlement", "name": "聚居地", "description": "幸存者建立的简陋定居点"},
                    {"id": "wasteland", "name": "废土", "description": "荒芜的危险地带"},
                    {"id": "bunker", "name": "地下掩体", "description": "核战前的避难所"},
                    {"id": "raider_camp", "name": "掠夺者营地", "description": "危险掠夺者的据点"}
                ]
            },
            {
                "id": "sky_city",
                "name": "天空之城",
                "description": "漂浮在云端的天空之城，只有贵族才能居住",
                "core_conflict": "阶级矛盾激化，底层人民开始反抗",
                "default_locations": [
                    {"id": "noble_district", "name": "贵族区", "description": "天空之城的核心区域"},
                    {"id": "cloud_market", "name": "云间市场", "description": "商人交易的地方"},
                    {"id": "wind_temple", "name": "风之神殿", "description": "维持城市浮空的魔法核心"},
                    {"id": "lower_deck", "name": "下层甲板", "description": "平民和工人居住的区域"}
                ]
            },
            {
                "id": "ancient_ruins",
                "name": "古代遗迹",
                "description": "被遗忘的古代遗迹，隐藏着失落的文明",
                "core_conflict": "探索者与守护者之间的冲突，古代秘密即将揭露",
                "default_locations": [
                    {"id": "temple", "name": "神庙", "description": "古代文明的宗教中心"},
                    {"id": "tomb", "name": "陵墓", "description": "埋葬古代王者的地方"},
                    {"id": "library", "name": "图书馆", "description": "保存古代知识的场所"},
                    {"id": "chamber", "name": "密室", "description": "隐藏着秘密的地下室"}
                ]
            },
            {
                "id": "dimensional_rift",
                "name": "维度裂缝",
                "description": "多维度交错的奇幻世界，现实与梦境重叠",
                "core_conflict": "时间线错乱，过去和未来的人同时出现",
                "default_locations": [
                    {"id": "rift_zone", "name": "裂缝区", "description": "维度交汇的危险地带"},
                    {"id": "dream_realm", "name": "梦境领域", "description": "由梦境构成的奇异空间"},
                    {"id": "time_station", "name": "时间站", "description": "连接不同时间线的枢纽"},
                    {"id": "reality_anchor", "name": "现实锚点", "description": "维持现实稳定的关键地点"}
                ]
            },
            {
                "id": "eternal_night",
                "name": "永恒之夜",
                "description": "被黑暗笼罩的永恒之夜，只有魔法之光才能照亮",
                "core_conflict": "黑暗势力崛起，光明与黑暗的最终决战",
                "default_locations": [
                    {"id": "light_tower", "name": "光明塔", "description": "少数提供光明的地方"},
                    {"id": "shadow_market", "name": "暗影市场", "description": "在黑暗中交易的神秘市场"},
                    {"id": "ancient_cathedral", "name": "古老大教堂", "description": "抵抗黑暗的圣殿"},
                    {"id": "void_zone", "name": "虚空区", "description": "完全被黑暗吞噬的区域"}
                ]
            },
            {
                "id": "tech_magic_fusion",
                "name": "科技魔法融合",
                "description": "魔法与科技融合的未来世界，新旧力量冲突",
                "core_conflict": "魔法与科技的冲突，两种力量水火不容",
                "default_locations": [
                    {"id": "tech_corp", "name": "科技公司", "description": "研发科技魔法融合技术的企业"},
                    {"id": "mage_guild", "name": "法师公会", "description": "传统魔法师的聚集地"},
                    {"id": "fusion_lab", "name": "融合实验室", "description": "研究魔法科技融合的实验室"},
                    {"id": "neutral_zone", "name": "中立区", "description": "两派势力协商的地方"}
                ]
            },
            {
                "id": "elemental_world",
                "name": "元素世界",
                "description": "由七大元素构成的世界，元素失衡引发灾难",
                "core_conflict": "元素失衡，世界正在崩塌",
                "default_locations": [
                    {"id": "fire_volcano", "name": "火焰火山", "description": "火元素的聚集地"},
                    {"id": "water_temple", "name": "水之神殿", "description": "水元素的圣殿"},
                    {"id": "wind_peak", "name": "风之峰", "description": "风元素的至高点"},
                    {"id": "earth_core", "name": "地心", "description": "土元素的核心"}
                ]
            },
            {
                "id": "cursed_land",
                "name": "诅咒之地",
                "description": "被诅咒的诅咒之地，所有人都背负着罪孽",
                "core_conflict": "古代封印即将破除，邪恶力量即将苏醒",
                "default_locations": [
                    {"id": "cursed_castle", "name": "诅咒城堡", "description": "被诅咒的王室居所"},
                    {"id": "sacred_ground", "name": "圣地", "description": "唯一未被诅咒的地方"},
                    {"id": "sin_altar", "name": "罪孽祭坛", "description": "赎罪或加深罪孽的地方"},
                    {"id": "redemption_church", "name": "救赎教堂", "description": "寻求救赎的场所"}
                ]
            },
            {
                "id": "mythical_age",
                "name": "神话时代",
                "description": "神与凡人共存的神话时代，命运交织",
                "core_conflict": "被封印的古老神明即将复活",
                "default_locations": [
                    {"id": "olympus", "name": "奥林匹斯", "description": "众神的居所"},
                    {"id": "mortal_city", "name": "凡人城市", "description": "人类居住的地方"},
                    {"id": "underworld", "name": "冥界", "description": "死者的领域"},
                    {"id": "fate_temple", "name": "命运神殿", "description": "决定命运的地方"}
                ]
            },
            {
                "id": "shattered_continent",
                "name": "破碎大陆",
                "description": "被战争撕裂的破碎大陆，和平只是奢望",
                "core_conflict": "外敌入侵，内部却仍在争权夺利",
                "default_locations": [
                    {"id": "war_zone", "name": "战区", "description": "前线战场"},
                    {"id": "refugee_camp", "name": "难民营", "description": "流离失所者的临时居所"},
                    {"id": "command_center", "name": "指挥中心", "description": "军事指挥所"},
                    {"id": "peace_negotiation", "name": "和谈地", "description": "各方谈判的地点"}
                ]
            },
            {
                "id": "virtual_world",
                "name": "虚拟世界",
                "description": "由数据构成的虚拟世界，真实与虚假难辨",
                "core_conflict": "科技失控，人工智能开始反抗人类",
                "default_locations": [
                    {"id": "data_stream", "name": "数据流", "description": "信息流动的通道"},
                    {"id": "server_farm", "name": "服务器农场", "description": "虚拟世界的核心"},
                    {"id": "code_maze", "name": "代码迷宫", "description": "复杂的程序结构"},
                    {"id": "reality_gate", "name": "现实之门", "description": "连接虚拟与现实的接口"}
                ]
            },
            {
                "id": "eastern_kingdom",
                "name": "东方王国",
                "description": "充满异域风情的东方王国，神秘而古老",
                "core_conflict": "权力真空，旧秩序崩塌新秩序未建立",
                "default_locations": [
                    {"id": "imperial_palace", "name": "皇宫", "description": "皇帝的居所"},
                    {"id": "temple_mountain", "name": "圣山", "description": "宗教圣地"},
                    {"id": "silk_road", "name": "丝绸之路", "description": "商业贸易要道"},
                    {"id": "martial_arts_school", "name": "武馆", "description": "武者聚集的地方"}
                ]
            }
        ]
    
    def get_templates(self) -> List[Dict]:
        """获取世界模板列表"""
        return self.world_templates
    
    def get_template_by_id(self, template_id: str) -> Optional[Dict]:
        """根据ID获取模板"""
        for template in self.world_templates:
            if template["id"] == template_id:
                return template
        return None
    
    def create_world(self, request: WorldCreateRequest) -> World:
        """创建世界"""
        # 验证必填字段
        if not request.name or not request.name.strip():
            raise ValueError("世界名称不能为空")
        if not request.description or not request.description.strip():
            raise ValueError("世界描述不能为空")
        if not request.core_conflict or not request.core_conflict.strip():
            raise ValueError("核心冲突不能为空")
        
        world_id = str(uuid.uuid4())
        
        # 如果使用模板，加载模板信息
        locations = []
        if request.template_type and request.template_type != "custom":
            template = self.get_template_by_id(request.template_type)
            if template:
                try:
                    # 验证并创建地点对象
                    default_locations = template.get("default_locations", [])
                    for loc in default_locations:
                        # 验证地点数据格式
                        if not isinstance(loc, dict):
                            continue
                        if "id" not in loc or "name" not in loc or "description" not in loc:
                            continue
                        locations.append(Location(**loc))
                except Exception as e:
                    # 如果模板地点创建失败，记录错误但继续使用空地点列表
                    print(f"警告：模板地点创建失败: {e}")
                    locations = []
        
        world = World(
            id=world_id,
            name=request.name.strip(),
            description=request.description.strip(),
            core_conflict=request.core_conflict.strip(),
            locations=locations,
            template_type=request.template_type or "custom",
            current_time="公元1024年·冬"  # 默认时间
        )
        
        self.worlds[world_id] = world
        return world
    
    def get_world(self, world_id: str) -> Optional[World]:
        """获取世界信息"""
        return self.worlds.get(world_id)
    
    def create_character(self, world_id: str, request: CharacterCreateRequest) -> Character:
        """创建角色"""
        # 验证世界是否存在
        if world_id not in self.worlds:
            raise ValueError(f"世界 {world_id} 不存在")
        
        character_id = str(uuid.uuid4())
        
        # 从initial_relationships中提取location（如果有）
        current_location = request.initial_relationships.get("location", "")
        # 移除location，只保留角色关系
        relationships = {k: v for k, v in request.initial_relationships.items() if k != "location"}
        
        character = Character(
            id=character_id,
            name=request.name,
            gender=request.gender,
            personality=request.personality,
            identity=request.identity,
            private_goal=request.private_goal,
            current_location=current_location,
            relationships=relationships,
            state={}
        )
        
        self.characters[character_id] = character
        
        # 将角色添加到世界的字符列表（如果需要）
        # 这里简化处理，角色独立存储
        
        return character
    
    def get_character(self, character_id: str) -> Optional[Character]:
        """获取角色信息"""
        return self.characters.get(character_id)
    
    def get_world_characters(self, world_id: str) -> List[Character]:
        """获取世界中的所有角色"""
        # 简化版：返回所有角色（实际应该根据world_id过滤）
        return list(self.characters.values())
    
    def delete_character(self, character_id: str) -> bool:
        """删除角色"""
        if character_id in self.characters:
            del self.characters[character_id]
            return True
        return False
    
    def list_worlds(self) -> List[World]:
        """列出所有世界"""
        return list(self.worlds.values())


# 全局服务实例
world_service = WorldService()

