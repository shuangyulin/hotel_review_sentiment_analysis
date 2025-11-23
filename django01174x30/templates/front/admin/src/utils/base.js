const base = {
    get() {
        return {
            url : "http://localhost:8080/django01174x30/",
            name: "django01174x30",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/front/dist/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "基于深度学习的酒店评论文本情感分析研究"
        } 
    }
}
export default base
