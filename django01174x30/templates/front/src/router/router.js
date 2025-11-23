import VueRouter from 'vue-router'
//引入组件
import Index from '../pages'
import Home from '../pages/home/home'
import Login from '../pages/login/login'
import Register from '../pages/register/register'
import Center from '../pages/center/center'
import Messages from '../pages/messages/list'
import Storeup from '../pages/storeup/list'
import News from '../pages/news/news-list'
import NewsDetail from '../pages/news/news-detail'
import payList from '../pages/pay'

import yonghuList from '../pages/yonghu/list'
import yonghuDetail from '../pages/yonghu/detail'
import yonghuAdd from '../pages/yonghu/add'
import hotelinfoList from '../pages/hotelinfo/list'
import hotelinfoDetail from '../pages/hotelinfo/detail'
import hotelinfoAdd from '../pages/hotelinfo/add'
import qingganfenxiList from '../pages/qingganfenxi/list'
import qingganfenxiDetail from '../pages/qingganfenxi/detail'
import qingganfenxiAdd from '../pages/qingganfenxi/add'
import hotelinfoforecastList from '../pages/hotelinfoforecast/list'
import hotelinfoforecastDetail from '../pages/hotelinfoforecast/detail'
import hotelinfoforecastAdd from '../pages/hotelinfoforecast/add'
import newstypeList from '../pages/newstype/list'
import newstypeDetail from '../pages/newstype/detail'
import newstypeAdd from '../pages/newstype/add'
import aboutusList from '../pages/aboutus/list'
import aboutusDetail from '../pages/aboutus/detail'
import aboutusAdd from '../pages/aboutus/add'
import discusshotelinfoList from '../pages/discusshotelinfo/list'
import discusshotelinfoDetail from '../pages/discusshotelinfo/detail'
import discusshotelinfoAdd from '../pages/discusshotelinfo/add'

const originalPush = VueRouter.prototype.push
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}

//配置路由
export default new VueRouter({
	routes:[
		{
      path: '/',
      redirect: '/index/home'
    },
		{
			path: '/index',
			component: Index,
			children:[
				{
					path: 'home',
					component: Home
				},
				{
					path: 'center',
					component: Center,
				},
				{
					path: 'pay',
					component: payList,
				},
				{
					path: 'messages',
					component: Messages
				},
				{
					path: 'storeup',
					component: Storeup
				},
				{
					path: 'news',
					component: News
				},
				{
					path: 'newsDetail',
					component: NewsDetail
				},
				{
					path: 'yonghu',
					component: yonghuList
				},
				{
					path: 'yonghuDetail',
					component: yonghuDetail
				},
				{
					path: 'yonghuAdd',
					component: yonghuAdd
				},
				{
					path: 'hotelinfo',
					component: hotelinfoList
				},
				{
					path: 'hotelinfoDetail',
					component: hotelinfoDetail
				},
				{
					path: 'hotelinfoAdd',
					component: hotelinfoAdd
				},
				{
					path: 'qingganfenxi',
					component: qingganfenxiList
				},
				{
					path: 'qingganfenxiDetail',
					component: qingganfenxiDetail
				},
				{
					path: 'qingganfenxiAdd',
					component: qingganfenxiAdd
				},
				{
					path: 'hotelinfoforecast',
					component: hotelinfoforecastList
				},
				{
					path: 'hotelinfoforecastDetail',
					component: hotelinfoforecastDetail
				},
				{
					path: 'hotelinfoforecastAdd',
					component: hotelinfoforecastAdd
				},
				{
					path: 'newstype',
					component: newstypeList
				},
				{
					path: 'newstypeDetail',
					component: newstypeDetail
				},
				{
					path: 'newstypeAdd',
					component: newstypeAdd
				},
				{
					path: 'aboutus',
					component: aboutusList
				},
				{
					path: 'aboutusDetail',
					component: aboutusDetail
				},
				{
					path: 'aboutusAdd',
					component: aboutusAdd
				},
				{
					path: 'discusshotelinfo',
					component: discusshotelinfoList
				},
				{
					path: 'discusshotelinfoDetail',
					component: discusshotelinfoDetail
				},
				{
					path: 'discusshotelinfoAdd',
					component: discusshotelinfoAdd
				},
			]
		},
		{
			path: '/login',
			component: Login
		},
		{
			path: '/register',
			component: Register
		},
	]
})
