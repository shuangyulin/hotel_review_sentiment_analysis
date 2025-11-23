<template>
	<div class="home-preview">



		<!-- 关于我们 -->
		<div id="about" class="animate__animated">
			<div class="about_item">
				<div class="about_title_box">
					<div class="about_title">{{aboutUsDetail.title}}</div>
					<div class="about_subtitle">{{aboutUsDetail.subtitle}}</div>
				</div>
				<div class="about_img">
					<img :src="baseUrl + aboutUsDetail.picture1">
					<img :src="baseUrl + aboutUsDetail.picture2">
					<img :src="baseUrl + aboutUsDetail.picture3">
				</div>
				<div class="about_content ql-snow ql-editor" v-html="aboutUsDetail.content"></div>
				<div class="about_idea1" />
				<div class="about_idea2" />
				<div class="about_idea3" />
				<div class="about_idea4" />
				<div class="about_more" @click="toDetail('aboutusDetail',aboutUsDetail)">
					<span>查看更多</span>
					<span class="icon iconfont icon-jiantou25"></span>
				</div>
			</div>
		</div>
		<!-- 关于我们 -->

		<!-- 新闻资讯 -->
		<div id="animate_newsnews" class="news animate__animated">
			<div class="news_title_box">
				<span class="news_title">公告信息</span>
				<span class="news_subhead">{{'news'.toUpperCase()}}</span>
			</div>
			<div class="list list26 index-pv1">
				<div class="list-body-top">
					<div v-if="newsList.length>0" class="list-item1" @click="toDetail('newsDetail', newsList[0])">
						<div class="img"><img :src="baseUrl + newsList[0].picture" /></div>
						<div class="name">{{newsList[0].title}}</div>
					</div>
					<div class="list-body-right">
						<div v-if="newsList.length>1" class="list-item2" @click="toDetail('newsDetail', newsList[1])">
							<div class="img"><img :src="baseUrl + newsList[1].picture" /></div>
							<div class="news_info">
								<div class="name">{{newsList[1].title}}</div>
								<div class="desc">{{newsList[1].introduction}}</div>
								<span class="time">{{newsList[1].addtime.split(' ')[0]}}</span>
							</div>
						</div>
						<div v-if="newsList.length>2" class="list-item2" @click="toDetail('newsDetail', newsList[2])">
							<div class="img"><img :src="baseUrl + newsList[2].picture" /></div>
							<div class="news_info">
								<div class="name">{{newsList[2].title}}</div>
								<div class="desc">{{newsList[2].introduction}}</div>
								<span class="time">{{newsList[2].addtime.split(' ')[0]}}</span>
							</div>
						</div>
					</div>
				</div>
				<div class="list-body-bottom">
					<div v-for="(item,index) in newsList" v-if="index>2" :key="index" class="list-item3" @click="toDetail('newsDetail', item)">
						<div class="name">{{item.title}}</div>
						<span class="time">{{item.addtime.split(' ')[0]}}</span>
					</div>
				</div>
			</div>
			<div class="moreBtn" @click="moreBtn('news')">
				<span class="text">查看更多</span>
				<i class="icon iconfont icon-gengduo1"></i>
			</div>
		</div>
		<!-- 新闻资讯 -->
		<!-- 商品推荐 -->
		<div id="animate_recommendhotelinfo" class="recommend animate__animated">
			<div class="recommend_title_box">
				<span class="recommend_title">酒店信息推荐</span>
				<span class="recommend_subhead">{{'hotelinfo'.toUpperCase()}} RECOMMEND</span>
			</div>
			<div v-if="hotelinfoRecommend.length" class="list list16 index-pv1">
				<div v-for="item,index in hotelinfoRecommend" :key="index"  @click="toDetail('hotelinfoDetail', item)" class="list-item animation-box">
					<div class="img">
						<img v-if="preHttp(item.imgurl)" :src="item.imgurl.split(',')[0]" alt="" />
						<img v-else :src="baseUrl + (item.imgurl?item.imgurl.split(',')[0]:'')" alt="" />
					</div>
					<div class="infoBox">
						<div class="info-left">
							<div class="name">{{item.hotelname}}</div>
							<div class="name">评分:{{item.score}}</div>
							<div class="name">{{item.cityname}}</div>
							<div class="name">{{item.address}}</div>
							<div class="time_item">
								<span class="icon iconfont icon-shijian21"></span>
								<span class="label">发布时间：</span>
								<span class="text">{{item.addtime.split(' ')[0]}}</span>
							</div>
							<div class="collect_item">
								<span class="icon iconfont icon-shoucang10"></span>
								<span class="label">收藏：</span>
								<span class="text">{{item.storeupnum}}</span>
							</div>
							<div class="view_item">
								<span class="icon iconfont icon-chakan9"></span>
								<span class="label">浏览次数：</span>
								<span class="text">{{item.clicknum}}</span>
							</div>
						</div>
						<div class="desc ql-snow ql-editor" v-html="item.detailurl"></div>
					</div>
				</div>
			</div>
			<div class="moreBtn" @click="moreBtn('hotelinfo')">
				<span class="text">查看更多</span>
				<i class="icon iconfont icon-gengduo1"></i>
			</div>
		</div>
		<!-- 商品推荐 -->
	</div>
</template>

<script>
import 'animate.css'
import Swiper from "swiper";

	export default {
		//数据集合
		data() {
			return {
				baseUrl: '',
				aboutUsDetail: {},
				newsList: [],
				hotelinfoRecommend: [],





			}
		},
		created() {
			this.baseUrl = this.$config.baseUrl;
			this.getNewsList();
			this.getAboutUs();
			this.getList();
		},
		mounted() {
			window.addEventListener('scroll', this.handleScroll)
			setTimeout(()=>{
				this.handleScroll()
			},100)
			
			this.swiperChanges()
		},
		beforeDestroy() {
			window.removeEventListener('scroll', this.handleScroll)
		},
		//方法集合
		methods: {
			swiperChanges() {
				setTimeout(()=>{
				},750)
			},


			handleScroll() {
				let arr = [
					{id:'about',css:'animate__'},
					{id:'system',css:'animate__'},
					{id:'animate_recommendhotelinfo',css:'animate__'},
					{id:'animate_newsnews',css:'animate__'},
				]
			
				for (let i in arr) {
					let doc = document.getElementById(arr[i].id)
					if (doc) {
						let top = doc.offsetTop
						let win_top = window.innerHeight + window.pageYOffset
						// console.log(top,win_top)
						if (win_top > top && doc.classList.value.indexOf(arr[i].css) < 0) {
							// console.log(doc)
							doc.classList.add(arr[i].css)
						}
					}
				}
			},
			preHttp(str) {
				return str && str.substr(0,4)=='http';
			},
			preHttp2(str) {
				return str && str.split(',w').length>1;
			},
			getAboutUs() {
				this.$http.get('aboutus/detail/1', {}).then(res => {
					if(res.data.code == 0) {
						this.aboutUsDetail = res.data.data;
					}
				})
			},
			getNewsList() {
				let data = {
					page: 1,
					limit: 7,
					sort: 'addtime',
					order: 'desc'
				}
				this.$http.get('news/list', {params: data}).then(res => {
					if (res.data.code == 0) {
						this.newsList = res.data.data.list;
					
					}
				});
			},
			getList() {
				let autoSortUrl = "";
				let data = {}
				autoSortUrl = "hotelinfo/autoSort";
				if(localStorage.getItem('frontToken')) {
					autoSortUrl = "hotelinfo/autoSort2";
				}
				data = {
					page: 1,
					limit: 8,
				}
				this.$http.get(autoSortUrl, {params: data}).then(res => {
					if (res.data.code == 0) {
						this.hotelinfoRecommend = res.data.data.list;
					}
				});
			
			},
			toDetail(path, item) {
				this.$router.push({path: '/index/' + path, query: {id: item.id}});
			},
			moreBtn(path) {
				this.$router.push({path: '/index/' + path});
			}
		}
	}
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.home-preview {
		margin: 0px auto;
		flex-direction: column;
		background: #fff;
		display: flex;
		width: 100%;
		#about {
			padding: 40px 0 50px;
			margin: 0;
			background: #fff;
			width: 100%;
			height: auto;
			order: 1;
			.about_item {
				padding: 0;
				margin: 0px auto;
				z-index: 9;
				overflow: hidden;
				background: url(http://codegen.caihongy.cn/20240921/5f2dedc595b44e978004f4747c2b6a4d.png) no-repeat left 100px;
				display: block;
				width: 1200px;
				position: relative;
				flex-wrap: wrap;
				height: 600px;
				.about_title_box {
					padding: 0 0 20px;
					margin: 0 0 60px;
					background: url(http://codegen.caihongy.cn/20240921/d1174ef38e674130b0bd28e07897ab45.png) no-repeat center bottom;
					display: flex;
					width: 100%;
					justify-content: center;
					position: relative;
					text-align: left;
					.about_title {
						margin: 0 10px 0 0;
						color: #333;
						background: none;
						width: auto;
						font-size: 26px;
						line-height: 40px;
						text-align: center;
					}
					.about_subtitle {
						margin: 0;
						color: #999;
						width: auto;
						font-size: 18px;
						line-height: 40px;
						text-align: center;
					}
				}
				.about_img {
					padding: 0;
					margin: 0;
					top: 150px;
					left: 50px;
					background: none;
					display: flex;
					width: 480px;
					position: absolute;
					flex-wrap: wrap;
					height: 400px;
					img:nth-child(1) {
						margin: 0;
						object-fit: cover;
						display: block;
						width: 100%;
						height: 100%;
					}
					img:nth-child(2) {
						margin: 0 10px;
						flex: 1;
						object-fit: cover;
						display: none;
						height: 120px;
					}
					img:nth-child(3) {
						margin: 0 10px;
						flex: 1;
						object-fit: cover;
						display: none;
						height: 120px;
					}
				}
				.about_content {
					padding: 20px;
					margin: 30px 0 0;
					overflow: hidden;
					color: #333;
					text-indent: 2em;
					background: linear-gradient(90deg, rgba(230,204,166,0) 0%, rgba(230,204,166,.1) 100%);
					width: 50%;
					font-size: 16px;
					line-height: 30px;
					float: right;
					height: 330px;
				}
				.about_idea1 {
					z-index: -1;
					top: 0;
					background: #d10602;
					display: none;
					width: 50%;
					position: absolute;
					right: 0;
					height: 400px;
				}
				.about_idea2 {
					background: url(http://codegen.caihongy.cn/20201114/7856ba26477849ea828f481fa2773a95.jpg) 0% 0% / cover no-repeat;
					display: none;
					width: 285px;
					height: 100px;
				}
				.about_idea3 {
					background: url(http://codegen.caihongy.cn/20201114/7856ba26477849ea828f481fa2773a95.jpg) 0% 0% / cover no-repeat;
					display: none;
					width: 285px;
					height: 100px;
				}
				.about_idea4 {
					background: url(http://codegen.caihongy.cn/20201114/7856ba26477849ea828f481fa2773a95.jpg) 0% 0% / cover no-repeat;
					display: none;
					width: 285px;
					height: 100px;
				}
				.about_more {
					border: 0px solid #999;
					padding: 0 20px;
					margin: 0;
					background: #475a8310;
					bottom: 55px;
					display: block;
					width: auto;
					line-height: 32px;
					position: absolute;
					right: 0;
					text-align: right;
					span:nth-child(1) {
						color: #333;
						font-size: 15px;
					}
					span:nth-child(2) {
						color: #333;
						font-size: 15px;
					}
				}
				.about_more:hover {
					cursor: pointer;
					opacity: 1;
				}
			}
		}
		.news {
			padding: 50px 0 30px;
			margin: 0;
			background: url(http://codegen.caihongy.cn/20240921/fc867784e82d44b4806d642a4666ddbd.jpg) fixed no-repeat center top / cover,#fff;
			width: 100%;
			position: relative;
			order: 2;
			.news_title_box {
				padding: 0 0 20px;
				margin: 0 0 40px;
				background: url(http://codegen.caihongy.cn/20240921/d1174ef38e674130b0bd28e07897ab45.png) no-repeat center bottom;
				display: flex;
				width: 100%;
				justify-content: center;
				position: relative;
				text-align: left;
				.news_title {
					margin: 0 10px 0 0;
					color: #333;
					background: none;
					width: auto;
					font-size: 26px;
					line-height: 40px;
					text-align: center;
				}
				.news_subhead {
					margin: 0;
					color: #999;
					width: auto;
					font-size: 18px;
					line-height: 40px;
					text-align: center;
				}
			}
			.index-pv1 .animation-box:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
				z-index: 1;
			}
			.index-pv1 .animation-box img:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
			}
			.list26 {
				padding: 0;
				margin: 0 auto;
				overflow: hidden;
				background: none;
				width: 1200px;
				.list-body-top {
					margin: 0px 0 0;
					overflow: hidden;
					display: flex;
					width: 100%;
					justify-content: space-between;
					align-items: flex-start;
					height: auto;
					.list-item1 {
						cursor: pointer;
						width: 32%;
						height: auto;
						.img {
							overflow: hidden;
							width: 100%;
							height: 280px;
							img {
								transform: scale(1);
								object-fit: cover;
								width: 100%;
								transition: all 1s ease 0s;
								height: 100%;
							}
						}
						.name {
							overflow: hidden;
							color: #333;
							white-space: nowrap;
							background: #fff;
							width: 100%;
							font-size: 15px;
							line-height: 60px;
							text-overflow: ellipsis;
							transition: all 0.3s ease 0s;
							text-align: center;
							height: 60px;
						}
					}
					.list-item1:hover {
						.img {
							img {
								transform: scale(1.05);
								transition: all 1s ease 0s;
							}
						}
						.name {
							color: #333;
							background: #c7cfe180;
						}
					}
					.list-body-right {
						overflow: hidden;
						flex-direction: column;
						display: flex;
						width: 66%;
						justify-content: space-between;
						height: 340px;
						.list-item2 {
							cursor: pointer;
							padding: 18px;
							background: #fff;
							display: flex;
							width: 100%;
							align-items: center;
							transition: all 0.3s ease 0s;
							height: 160px;
							.img {
								width: 168px;
								height: 124px;
								img {
									transform: scale(1);
									object-fit: cover;
									width: 100%;
									transition: all 1s ease 0s;
									height: 100%;
								}
							}
							.news_info {
								margin: 0 0 0 20px;
								.name {
									overflow: hidden;
									color: #333;
									white-space: nowrap;
									width: 100%;
									font-size: 15px;
									line-height: 30px;
									text-overflow: ellipsis;
									transition: all 0.3s ease 0s;
									height: 30px;
								}
								.desc {
									margin: 10px 0;
									overflow: hidden;
									color: #555;
									width: 100%;
									font-size: 15px;
									line-height: 24px;
									transition: all 0.3s ease 0s;
									height: 48px;
								}
								.time {
									color: #666;
									font-size: 15px;
									float: right;
									transition: all 0.3s ease 0s;
								}
							}
						}
						.list-item2:hover {
							background: #c7cfe180;
							.img {
								img {
									transform: scale(1.05);
								}
							}
							.news_info {
								.name {
									color: #000;
								}
								.desc {
									color: #333;
								}
								.time {
									color: #666;
								}
							}
						}
					}
				}
				.list-body-bottom {
					padding: 0;
					margin: 20px 0 0;
					display: flex;
					width: 100%;
					justify-content: space-between;
					flex-wrap: wrap;
					height: auto;
					.list-item3 {
						cursor: pointer;
						padding: 0 10px;
						margin: 0 0 20px;
						background: #fff;
						display: flex;
						width: 49%;
						justify-content: space-between;
						transition: all 0.3s ease 0s;
						height: 60px;
						.name {
							padding: 0 0 0 10px;
							overflow: hidden;
							color: #333;
							white-space: nowrap;
							width: calc(100% - 100px);
							font-size: 15px;
							line-height: 60px;
							text-overflow: ellipsis;
							transition: all 0.3s ease 0s;
							height: 60px;
						}
						.time {
							color: #666;
							width: 90px;
							font-size: 15px;
							line-height: 60px;
							transition: all 0.3s ease 0s;
							text-align: right;
						}
					}
					.list-item3:hover {
						background: #c7cfe180;
						.name {
							color: #000;
						}
						.time {
							color: #666;
						}
					}
				}
			}
			.moreBtn {
				border: 0px solid #999;
				cursor: pointer;
				padding: 0 20px;
				margin: 10px calc((100% - 1200px)/2)  0 0;
				background: rgba(255,255,255,.9);
				display: inline-block;
				width: auto;
				line-height: 32px;
				float: right;
				text-align: center;
				.text {
					color: #333;
					font-size: 15px;
				}
				.icon {
					color: #333;
					font-size: 15px;
				}
			}
		}
		.recommend {
			padding: 30px 0 20px;
			margin: 0;
			background: url(http://codegen.caihongy.cn/20240921/ebc35c8acefe4345b647fbb80cf13e74.jpg) fixed no-repeat center top / cover,#fff;
			width: 100%;
			position: relative;
			.recommend_title_box {
				padding: 0 0 20px;
				margin: 0 0 60px;
				background: url(http://codegen.caihongy.cn/20240921/d1174ef38e674130b0bd28e07897ab45.png) no-repeat center bottom;
				width: 100%;
				position: relative;
				text-align: center;
				.recommend_title {
					margin: 0 10px 0 0;
					color: #333;
					background: none;
					width: auto;
					font-size: 26px;
					line-height: 40px;
					text-align: center;
				}
				.recommend_subhead {
					margin: 0;
					color: #999;
					width: auto;
					font-size: 18px;
					line-height: 40px;
					text-align: center;
				}
			}
			.index-pv1 .animation-box {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				z-index: initial;
			}
			
			.index-pv1 .animation-box:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
				z-index: 1;
			}
			
			.index-pv1 .animation-box img {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
			}
			
			.index-pv1 .animation-box img:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
			}
			.list16 {
				padding: 0;
				margin: 40px auto 0;
				color: #333;
				background: none;
				display: flex;
				width: 1200px;
				font-size: 14px;
				justify-content: space-between;
				flex-wrap: wrap;
				height: auto;
				.list-item {
					padding: 0;
					margin: 0 0 20px;
					background: #fff;
					display: flex;
					width: 49%;
					position: relative;
					height: auto;
					.img {
						border: 0px solid #e8d1ad;
						padding: 10px;
						overflow: hidden;
						background: none;
						width: 200px;
						height: 200px;
						img {
							object-fit: cover;
							display: block;
							width: 100%;
							height: 100%;
						}
					}
					.infoBox {
						padding: 10px 10px;
						overflow: hidden;
						flex: 1;
						display: flex;
						height: auto;
						.info-left {
							padding: 0;
							width: 100%;
							line-height: 24px;
							.name {
								padding: 0 10px;
								overflow: hidden;
								color: #333;
								white-space: nowrap;
								font-weight: 600;
								width: 100%;
								font-size: 15px;
								line-height: 24px;
								text-overflow: ellipsis;
							}
							.price {
								padding: 0 10px;
								color: #f00;
								font-size: 16px;
								line-height: 2;
							}
							.time_item {
								padding: 0 10px;
								display: inline-block;
								.icon {
									margin: 0 2px 0 0;
									display: none;
								}
								.label {
								}
								.text {
								}
							}
							.publisher_item {
								padding: 0 10px;
								display: inline-block;
								.icon {
									margin: 0 2px 0 0;
									display: none;
								}
								.label {
								}
								.text {
								}
							}
							.like_item {
								padding: 0 10px;
								display: inline-block;
								.icon {
									margin: 0 2px 0 0;
									display: none;
								}
								.label {
								}
								.text {
								}
							}
							.collect_item {
								padding: 0 10px;
								display: inline-block;
								.icon {
									margin: 0 2px 0 0;
									display: none;
								}
								.label {
								}
								.text {
								}
							}
							.view_item {
								padding: 0 10px;
								display: inline-block;
								.icon {
									margin: 0 2px 0 0;
									display: none;
								}
								.label {
								}
								.text {
								}
							}
						}
						.desc {
							color: #666;
							flex: 1;
							display: none;
							font-size: 14px;
							line-height: 1.5;
						}
					}
				}
				.list-item:hover {
					cursor: pointer;
					background: #c7cfe180;
					.infoBox {
						.info-left {
							.name {
							}
							.price {
							}
							.time_item {
								.icon {
								}
								.label {
								}
								.text {
								}
							}
							.publisher_item {
								.icon {
								}
								.label {
								}
								.text {
								}
							}
							.like_item {
								.icon {
									color: #fff;
								}
								.label {
								}
								.text {
								}
							}
							.collect_item {
								.icon {
								}
								.label {
								}
								.text {
								}
							}
							.view_item {
								.icon {
								}
								.label {
								}
								.text {
								}
							}
						}
						.desc {
							color: #fff;
						}
					}
				}
			}
			.moreBtn {
				border: 0px solid #999;
				cursor: pointer;
				padding: 0 20px;
				margin: 0px calc((100% - 1200px)/2)  0 0;
				background: #475a8310;
				display: inline-block;
				width: auto;
				line-height: 32px;
				float: right;
				text-align: right;
				.text {
					color: #333;
					font-size: 15px;
				}
				.icon {
					color: #333;
					font-size: 15px;
				}
			}
		}
	}
</style>
