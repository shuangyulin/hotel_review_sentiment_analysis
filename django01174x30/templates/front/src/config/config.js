export default {
	baseUrl: 'http://localhost:8080/django01174x30/',
	name: '/django01174x30',
	indexNav: [
// frontMenu com.jlwl.entity.Menu@1cfbdfcc
		{
			name: '酒店信息',
			url: '/index/hotelinfo',
		},
		{
			name: '公告信息',
			url: '/index/news'
		},
		{
			name: '留言反馈',
			url: '/index/messages'
		},
	],
	cateList: [
		{
			name: '公告信息',
			refTable: 'newstype',
			refColumn: 'typename',
		},
	]
}
