import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def generate_tourism_data():
    np.random.seed(42)
    
    regions = ['北京', '上海', '广州', '深圳', '杭州', '成都', '西安', '重庆', 
               '南京', '苏州', '武汉', '长沙', '青岛', '厦门', '三亚', '昆明',
               '贵阳', '桂林', '黄山', '九寨沟']
    
    attraction_templates = {
        '北京': ['故宫博物院', '八达岭长城', '颐和园', '天坛公园', '圆明园遗址', '鸟巢体育场', '恭王府', '南锣鼓巷'],
        '上海': ['外滩', '南京路步行街', '豫园', '东方明珠', '迪士尼乐园', '朱家角古镇', '田子坊', '静安寺'],
        '广州': ['白云山', '广州塔', '陈家祠', '沙面岛', '长隆旅游度假区', '越秀公园', '黄埔军校旧址', '中山纪念堂'],
        '深圳': ['世界之窗', '欢乐谷', '东部华侨城', '小梅沙', '大梅沙', '莲花山公园', '深圳湾公园', '锦绣中华'],
        '杭州': ['西湖', '灵隐寺', '千岛湖', '宋城', '西溪湿地', '雷峰塔', '断桥残雪', '三潭印月'],
        '成都': ['大熊猫繁育研究基地', '宽窄巷子', '锦里古街', '青城山', '都江堰', '文殊院', '春熙路', '杜甫草堂'],
        '西安': ['秦始皇兵马俑', '大雁塔', '回民街', '西安城墙', '钟鼓楼', '华清池', '陕西历史博物馆', '华山'],
        '重庆': ['洪崖洞', '解放碑', '磁器口古镇', '长江索道', '武隆天生三桥', '大足石刻', '南山一棵树', '李子坝轻轨'],
        '南京': ['夫子庙', '中山陵', '总统府', '玄武湖', '秦淮河', '明孝陵', '鸡鸣寺', '南京大屠杀纪念馆'],
        '苏州': ['拙政园', '虎丘', '留园', '周庄古镇', '同里古镇', '苏州博物馆', '平江路', '狮子林'],
        '武汉': ['黄鹤楼', '东湖风景区', '武汉大学', '户部巷', '长江大桥', '湖北省博物馆', '楚河汉街', '木兰天池'],
        '长沙': ['橘子洲', '岳麓山', '世界之窗', '湖南省博物馆', '烈士公园', '天心阁', '太平老街', '马王堆汉墓'],
        '青岛': ['栈桥', '崂山', '八大关', '五四广场', '青岛啤酒博物馆', '金沙滩', '小鱼山', '信号山公园'],
        '厦门': ['鼓浪屿', '南普陀寺', '厦门大学', '曾厝垵', '中山路步行街', '胡里山炮台', '集美村', '环岛路'],
        '三亚': ['亚龙湾', '天涯海角', '蜈支洲岛', '大东海', '南山文化旅游区', '鹿回头公园', '三亚湾', '西岛'],
        '昆明': ['石林', '滇池', '翠湖公园', '云南民族村', '西山龙门', '金殿', '大观楼', '世博园'],
        '贵阳': ['青岩古镇', '黔灵山公园', '甲秀楼', '花溪公园', '天河潭', '红枫湖', '阳明祠', '文昌阁'],
        '桂林': ['漓江', '阳朔', '象鼻山', '两江四湖', '七星公园', '叠彩山', '独秀峰王城', '银子岩'],
        '黄山': ['黄山风景区', '宏村', '西递', '屯溪老街', '翡翠谷', '呈坎', '唐模', '徽州古城'],
        '九寨沟': ['九寨沟风景区', '黄龙', '牟尼沟', '松潘古城', '牟尼沟', '扎如沟', '树正沟', '则查洼沟']
    }
    
    seasons = ['春季', '夏季', '秋季', '冬季', '四季皆宜']
    consumption_items = ['门票', '餐饮', '住宿', '交通', '购物', '导游', '娱乐项目', '特色体验']
    
    all_data = []
    
    for region, attractions in attraction_templates.items():
        for attraction in attractions:
            popularity_score = np.random.uniform(60, 100)
            
            spring_visitors = int(np.random.uniform(50000, 500000) * (0.8 if np.random.random() > 0.5 else 1))
            summer_visitors = int(np.random.uniform(80000, 800000) * (1.2 if np.random.random() > 0.5 else 1))
            autumn_visitors = int(np.random.uniform(60000, 600000) * (0.9 if np.random.random() > 0.5 else 1))
            winter_visitors = int(np.random.uniform(40000, 400000) * (0.7 if np.random.random() > 0.5 else 1))
            
            avg_rating = round(np.random.uniform(1.0, 5.0), 1)
            
            avg_consumption = int(np.random.uniform(200, 3000))
            
            num_core_items = np.random.randint(2, 5)
            core_items = ', '.join(np.random.choice(consumption_items, num_core_items, replace=False))
            
            best_season = np.random.choice(seasons)
            
            play_duration = f"{np.random.randint(1, 5)}-{np.random.randint(5, 10)}小时" if np.random.random() > 0.5 else f"{np.random.randint(1, 3)}天"
            
            all_data.append({
                '景点名称': attraction,
                '所属地区': region,
                '热度评分': round(popularity_score, 1),
                '春季游玩人次': spring_visitors,
                '夏季游玩人次': summer_visitors,
                '秋季游玩人次': autumn_visitors,
                '冬季游玩人次': winter_visitors,
                '年度总人次': spring_visitors + summer_visitors + autumn_visitors + winter_visitors,
                '游客评分': avg_rating,
                '人均游玩消费': avg_consumption,
                '核心消费项目': core_items,
                '最佳游玩季节': best_season,
                '游玩时长建议': play_duration
            })
    
    df = pd.DataFrame(all_data)
    df = df.sort_values('热度评分', ascending=False).reset_index(drop=True)
    
    return df

def get_consumption_level(consumption):
    if consumption < 500:
        return '经济型 (<500元)'
    elif consumption < 1000:
        return '舒适型 (500-1000元)'
    elif consumption < 2000:
        return '品质型 (1000-2000元)'
    else:
        return '豪华型 (2000元+)'

def main():
    st.set_page_config(
        page_title="旅游出行目的地热度分析看板",
        page_icon="🏖️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🏖️ 旅游出行目的地热度分析交互式看板")
    st.markdown("---")
    
    df = generate_tourism_data()
    
    st.sidebar.header("🔍 筛选条件")
    st.sidebar.markdown("---")
    
    regions = sorted(df['所属地区'].unique().tolist())
    selected_regions = st.sidebar.multiselect(
        "选择地区（可多选）",
        options=regions,
        default=regions[:5] if len(regions) > 5 else regions,
        help="选择一个或多个地区进行分析"
    )
    
    season_options = ['全部'] + ['春季', '夏季', '秋季', '冬季', '四季皆宜']
    selected_season = st.sidebar.selectbox(
        "最佳游玩季节",
        options=season_options,
        index=0,
        help="筛选最佳游玩季节"
    )
    
    min_rating, max_rating = st.sidebar.slider(
        "游客评分范围",
        min_value=1.0,
        max_value=5.0,
        value=(1.0, 5.0),
        step=0.1,
        help="选择游客评分范围（最低-最高）"
    )
    
    min_consumption, max_consumption = st.sidebar.slider(
        "人均消费范围（元）",
        min_value=int(df['人均游玩消费'].min()),
        max_value=int(df['人均游玩消费'].max()),
        value=(int(df['人均游玩消费'].min()), int(df['人均游玩消费'].max())),
        help="选择消费金额范围"
    )
    
    filtered_df = df.copy()
    
    if selected_regions:
        filtered_df = filtered_df[filtered_df['所属地区'].isin(selected_regions)]
    
    if selected_season != '全部':
        filtered_df = filtered_df[filtered_df['最佳游玩季节'] == selected_season]
    
    filtered_df = filtered_df[
        (filtered_df['游客评分'] >= min_rating) &
        (filtered_df['游客评分'] <= max_rating)
    ]
    
    filtered_df = filtered_df[
        (filtered_df['人均游玩消费'] >= min_consumption) &
        (filtered_df['人均游玩消费'] <= max_consumption)
    ]
    
    if filtered_df.empty:
        st.warning("⚠️ 当前筛选条件下没有匹配的数据，请调整筛选条件。")
        return
    
    st.header("📊 基础统计")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="🏛️ 景点总数",
            value=f"{len(filtered_df)} 个",
            delta=f"占比 {len(filtered_df)/len(df)*100:.1f}%"
        )
    
    with col2:
        total_visitors = filtered_df['年度总人次'].sum()
        st.metric(
            label="👥 年度总游玩人次",
            value=f"{total_visitors/10000:.1f} 万",
            delta=f"占比 {total_visitors/df['年度总人次'].sum()*100:.1f}%"
        )
    
    with col3:
        avg_rating = filtered_df['游客评分'].mean()
        min_filtered_rating = filtered_df['游客评分'].min()
        max_filtered_rating = filtered_df['游客评分'].max()
        st.metric(
            label="⭐ 平均游客评分",
            value=f"{avg_rating:.2f} 分",
            delta=f"范围 {min_filtered_rating:.1f}-{max_filtered_rating:.1f} 分"
        )
    
    with col4:
        avg_consumption = filtered_df['人均游玩消费'].mean()
        st.metric(
            label="💰 平均人均消费",
            value=f"{avg_consumption:.0f} 元",
            delta=f"范围 {filtered_df['人均游玩消费'].min():.0f}-{filtered_df['人均游玩消费'].max():.0f} 元"
        )
    
    st.markdown("---")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.header("🔥 热度统计 - 热门景点 TOP5")
        st.caption(f"💡 按热度评分排序，已筛选：游客评分 {min_rating:.1f}-{max_rating:.1f} 分")
        
        top5 = filtered_df.nlargest(5, '热度评分')
        
        fig_top5 = px.bar(
            top5,
            x='热度评分',
            y='景点名称',
            orientation='h',
            color='游客评分',
            color_continuous_scale='RdYlGn',
            range_color=[1.0, 5.0],
            text='热度评分',
            hover_data={
                '所属地区': True,
                '游客评分': True,
                '热度评分': False,
                '年度总人次': True
            },
            title='热门景点 TOP5（按热度评分排序，颜色表示游客评分）'
        )
        
        fig_top5.update_layout(
            yaxis={'categoryorder': 'total ascending'},
            showlegend=False,
            height=400
        )
        
        fig_top5.update_traces(textposition='outside')
        
        st.plotly_chart(fig_top5, use_container_width=True)
        
        with st.expander("📋 查看 TOP5 详细信息"):
            display_cols = ['景点名称', '所属地区', '热度评分', '游客评分', '年度总人次', '人均游玩消费', '最佳游玩季节']
            st.dataframe(
                top5[display_cols].reset_index(drop=True),
                use_container_width=True,
                hide_index=True
            )
    
    with col_right:
        st.header("💰 消费统计")
        
        filtered_df['消费档次'] = filtered_df['人均游玩消费'].apply(get_consumption_level)
        
        consumption_stats = filtered_df.groupby('消费档次').agg({
            '景点名称': 'count',
            '人均游玩消费': 'mean',
            '年度总人次': 'sum'
        }).reset_index()
        
        consumption_stats.columns = ['消费档次', '景点数量', '平均消费金额', '总游玩人次']
        consumption_stats['数量占比'] = consumption_stats['景点数量'] / consumption_stats['景点数量'].sum() * 100
        
        level_order = ['经济型 (<500元)', '舒适型 (500-1000元)', '品质型 (1000-2000元)', '豪华型 (2000元+)']
        consumption_stats = consumption_stats.set_index('消费档次').reindex(level_order).reset_index()
        consumption_stats = consumption_stats[consumption_stats['景点数量'] > 0]
        
        fig_pie = px.pie(
            consumption_stats,
            values='景点数量',
            names='消费档次',
            color='消费档次',
            color_discrete_map={
                '经济型 (<500元)': '#4CAF50',
                '舒适型 (500-1000元)': '#2196F3',
                '品质型 (1000-2000元)': '#FF9800',
                '豪华型 (2000元+)': '#F44336'
            },
            hole=0.4,
            title='各消费档次景点数量占比'
        )
        
        fig_pie.update_traces(
            textposition='outside',
            textinfo='percent+label'
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
        
        st.subheader("平均消费金额")
        
        fig_bar = px.bar(
            consumption_stats,
            x='消费档次',
            y='平均消费金额',
            color='消费档次',
            color_discrete_map={
                '经济型 (<500元)': '#4CAF50',
                '舒适型 (500-1000元)': '#2196F3',
                '品质型 (1000-2000元)': '#FF9800',
                '豪华型 (2000元+)': '#F44336'
            },
            text_auto='.0f',
            title='各消费档次平均消费金额（元）'
        )
        
        fig_bar.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig_bar, use_container_width=True)
    
    st.markdown("---")
    
    st.header("📅 季节统计 - 各季节游玩人次占比")
    
    season_visitors = {
        '春季': filtered_df['春季游玩人次'].sum(),
        '夏季': filtered_df['夏季游玩人次'].sum(),
        '秋季': filtered_df['秋季游玩人次'].sum(),
        '冬季': filtered_df['冬季游玩人次'].sum()
    }
    
    season_df = pd.DataFrame({
        '季节': list(season_visitors.keys()),
        '游玩人次': list(season_visitors.values())
    })
    
    total_visitors = sum(season_visitors.values())
    season_df['占比'] = season_df['游玩人次'] / total_visitors * 100
    
    fig_season = make_subplots(
        rows=1, cols=2,
        specs=[[{"type": "domain"}, {"type": "xy"}]],
        subplot_titles=('各季节游玩人次占比', '各季节游玩人次分布')
    )
    
    colors_season = ['#4CAF50', '#FF5722', '#FFC107', '#2196F3']
    
    fig_season.add_trace(
        go.Pie(
            labels=season_df['季节'],
            values=season_df['游玩人次'],
            marker_colors=colors_season,
            hole=0.4,
            textposition='inside',
            textinfo='percent+label'
        ),
        row=1, col=1
    )
    
    fig_season.add_trace(
        go.Bar(
            x=season_df['季节'],
            y=season_df['游玩人次'],
            marker_color=colors_season,
            text=[f'{v/10000:.1f}万' for v in season_df['游玩人次']],
            textposition='outside'
        ),
        row=1, col=2
    )
    
    fig_season.update_layout(
        height=450,
        showlegend=False
    )
    
    fig_season.update_yaxes(title_text='游玩人次', row=1, col=2)
    
    st.plotly_chart(fig_season, use_container_width=True)
    
    season_best_stats = filtered_df.groupby('最佳游玩季节').agg({
        '景点名称': 'count',
        '年度总人次': 'sum'
    }).reset_index()
    
    season_best_stats.columns = ['最佳游玩季节', '景点数量', '年度总人次']
    
    st.subheader("📊 按最佳游玩季节统计")
    
    col_s1, col_s2 = st.columns(2)
    
    with col_s1:
        fig_season_best = px.bar(
            season_best_stats,
            x='最佳游玩季节',
            y='景点数量',
            color='最佳游玩季节',
            color_discrete_map={
                '春季': '#4CAF50',
                '夏季': '#FF5722',
                '秋季': '#FFC107',
                '冬季': '#2196F3',
                '四季皆宜': '#9C27B0'
            },
            text_auto=True,
            title='各最佳游玩季节景点数量'
        )
        fig_season_best.update_layout(showlegend=False, height=350)
        st.plotly_chart(fig_season_best, use_container_width=True)
    
    with col_s2:
        fig_season_visitors = px.bar(
            season_best_stats,
            x='最佳游玩季节',
            y='年度总人次',
            color='最佳游玩季节',
            color_discrete_map={
                '春季': '#4CAF50',
                '夏季': '#FF5722',
                '秋季': '#FFC107',
                '冬季': '#2196F3',
                '四季皆宜': '#9C27B0'
            },
            text=[f'{v/10000:.1f}万' for v in season_best_stats['年度总人次']],
            title='各最佳游玩季节年度总人次'
        )
        fig_season_visitors.update_layout(showlegend=False, height=350)
        st.plotly_chart(fig_season_visitors, use_container_width=True)
    
    st.markdown("---")
    
    st.header("📋 筛选后景点详情")
    
    display_columns = [
        '景点名称', '所属地区', '热度评分', '游客评分', 
        '人均游玩消费', '核心消费项目', '最佳游玩季节', 
        '游玩时长建议', '年度总人次'
    ]
    
    st.dataframe(
        filtered_df[display_columns].sort_values('热度评分', ascending=False).reset_index(drop=True),
        use_container_width=True,
        hide_index=True,
        column_config={
            '热度评分': st.column_config.NumberColumn('热度评分', format="%.1f"),
            '游客评分': st.column_config.NumberColumn('游客评分', format="%.1f"),
            '人均游玩消费': st.column_config.NumberColumn('人均消费（元）', format="%.0f"),
            '年度总人次': st.column_config.NumberColumn('年度总人次', format="%.0f")
        }
    )
    
    st.markdown("---")
    
    st.subheader("📈 地区分布统计")
    
    region_stats = filtered_df.groupby('所属地区').agg({
        '景点名称': 'count',
        '热度评分': 'mean',
        '游客评分': 'mean',
        '人均游玩消费': 'mean',
        '年度总人次': 'sum'
    }).reset_index()
    
    region_stats.columns = [
        '所属地区', '景点数量', '平均热度', '平均评分', 
        '平均消费', '年度总人次'
    ]
    
    region_stats = region_stats.sort_values('景点数量', ascending=False)
    
    fig_region = px.bar(
        region_stats,
        x='所属地区',
        y='景点数量',
        color='平均热度',
        color_continuous_scale='Viridis',
        text_auto=True,
        hover_data={
            '平均评分': ':.2f',
            '平均消费': ':.0f',
            '年度总人次': ':.0f'
        },
        title='各地区景点数量分布（颜色表示平均热度）'
    )
    
    fig_region.update_layout(height=400)
    st.plotly_chart(fig_region, use_container_width=True)
    
    st.markdown("---")
    
    st.caption("💡 数据说明：所有数据均为程序自动生成的虚拟数据，仅供演示使用。")
    st.caption(f"📊 数据更新时间：2026-04-28 | 总数据量：{len(df)} 条 | 筛选后：{len(filtered_df)} 条")

if __name__ == "__main__":
    main()
